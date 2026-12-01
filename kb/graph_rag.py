"""Part 6 — GraphRAG: answer by walking the knowledge graph, not by ranking chunks.

    seeds     entities/symbols named in the question  +  pages BM25 likes best
    expand    breadth-first walk up to `hops`, skipping structural edges and hub nodes
    textualize  typed facts  "head -[REL]-> tail  (source; evidence)"  + best chunk per reached page

Global/community summaries (Edge et al., 2024) are a stretch goal; this is the *local* variant.

    python -m kb.graph_rag "Can I use the 3D view together with map mode?"
    python -m kb.graph_rag --related "map mode"
"""
from __future__ import annotations

import argparse
import re
from collections import deque
from functools import lru_cache

from . import llm
from .flat_rag import generate
from .graph_build import canon, load
from .retriever import get_retriever, tokenize

SKIP_RELATIONS = {"IN_SECTION", "NEXT", "MEMBER_OF"}   # structural: they connect everything to everything
HUB_DEGREE = 40                                        # do not expand *through* nodes busier than this
MAX_FACTS = 40
MAX_PAGES = 6


@lru_cache(maxsize=1)
def graph():
    return load()


def _label(g, n: str) -> str:
    return g.nodes[n].get("label", n)


# --------------------------------------------------------------------------- seeds
def seeds(question: str, g=None, k_pages: int = 3) -> list[str]:
    """Return seed node ids for the question, most specific first, no duplicates:
      1. every Symbol / Entity node whose canonical label occurs in the question
         (match whole words; for single-word labels require length >= 4 to avoid noise),
      2. the pages of the top-`k_pages` BM25 chunks for the question ("page:<slug>").
    """
    g = g or graph()
    question_text = canon(question)
    candidates = []
    for node, data in g.nodes(data=True):
        node_type = data.get("type")
        if node_type not in {"Symbol", "Feature", "Method", "Option", "Event", "Library",
                             "Mode", "Component", "Value"}:
            continue
        label = canon(data.get("label", ""))
        if not label:
            continue
        if re.fullmatch(r"[a-z0-9_]+", label) and len(label) < 4:
            continue
        pattern = rf"(?<![a-z0-9_]){re.escape(label)}(?![a-z0-9_])"
        if re.search(pattern, question_text):
            candidates.append((label, node))

    candidates.sort(key=lambda item: (-len(item[0]), item[1]))
    result = list(dict.fromkeys(node for _, node in candidates))
    for chunk in get_retriever().search(question, k_pages):
        page_id = f"page:{chunk['slug']}"
        if page_id in g and page_id not in result:
            result.append(page_id)
    return result


# --------------------------------------------------------------------------- expand
def expand(g, start: list[str], hops: int = 2) -> tuple[set[str], list[tuple]]:
    """Breadth-first walk from the seeds over edges in BOTH directions (g.out_edges and
    g.in_edges), up to `hops` steps. Ignore edges whose relation is in SKIP_RELATIONS.
    A node with total degree > HUB_DEGREE may be reached but is not expanded further
    (seeds are always expanded). Returns (visited nodes, list of traversed edges as
    (u, v, data) tuples, each edge once)."""
    seeds_set = {node for node in start if node in g}
    visited = set(seeds_set)
    queue = deque((node, 0) for node in seeds_set)
    edges: list[tuple] = []
    seen_edges = set()

    def adjacent_edges(node: str):
        if g.is_multigraph():
            outgoing = g.out_edges(node, keys=True, data=True)
            incoming = g.in_edges(node, keys=True, data=True)
            for source, target, key, data in list(outgoing) + list(incoming):
                yield source, target, key, data
        else:
            outgoing = g.out_edges(node, data=True)
            incoming = g.in_edges(node, data=True)
            for source, target, data in list(outgoing) + list(incoming):
                yield source, target, None, data

    while queue:
        current, depth = queue.popleft()
        if depth >= hops:
            continue
        if current not in seeds_set and g.degree(current) > HUB_DEGREE:
            continue
        for source, target, key, data in adjacent_edges(current):
            if data.get("relation") in SKIP_RELATIONS:
                continue
            edge_id = (source, target, key) if key is not None else (
                source, target, data.get("relation"), data.get("layer"),
                data.get("source"), data.get("evidence"))
            if edge_id not in seen_edges:
                seen_edges.add(edge_id)
                edges.append((source, target, data))
            neighbor = target if source == current else source
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
    return visited, edges


# --------------------------------------------------------------------------- textualize
def _edge_score(d: dict, question_tokens: set[str], g, u, v) -> float:
    """Prefer semantic (llm) edges and edges whose endpoints share words with the question."""
    words = set(tokenize(_label(g, u) + " " + _label(g, v)))
    return {"llm": 3.0, "derived": 1.0}.get(d.get("layer"), 0.5) + len(words & question_tokens)


def textualize(g, question: str, nodes: set[str], edges: list[tuple]) -> tuple[str, list[str]]:
    """Turn the subgraph into LLM context. Returns (context text, page slugs used).

    * Facts: keep llm-layer and RELATED/LINKS_TO/MENTIONS edges, rank them with _edge_score,
      keep the top MAX_FACTS, one line each:
          Chart.layout -[REQUIRES]-> chart.load   [graph-nexus-api-chart-layout] "evidence..."
      (llm edges carry an evidence quote; other edges just the source slug).
    * Passages: for the reached pages (page:<slug> nodes), rank them by how many kept facts
      cite them, keep MAX_PAGES, and add the best BM25 chunk *from that page* for the question.
      Format passages as "[slug] text" so generate() can cite them.
    """
    question_tokens = set(tokenize(question))
    meaningful = [
        (u, v, data) for u, v, data in edges
        if data.get("layer") == "llm"
        or data.get("relation") in {"RELATED", "LINKS_TO", "MENTIONS"}
    ]
    meaningful.sort(key=lambda edge: -_edge_score(edge[2], question_tokens, g, edge[0], edge[1]))
    kept = meaningful[:MAX_FACTS]

    fact_lines = []
    page_counts: dict[str, int] = {}
    reached_pages = {node for node in nodes if node.startswith("page:") and node in g}
    for source, target, data in kept:
        relation = data.get("relation", "RELATED")
        citation = str(data.get("source", "unknown"))
        line = f"{_label(g, source)} -[{relation}]-> {_label(g, target)}   [{citation}]"
        if data.get("layer") == "llm" and data.get("evidence"):
            line += f' "{data["evidence"]}"'
        fact_lines.append(line)
        cited_page = f"page:{citation}"
        if cited_page in reached_pages:
            page_counts[cited_page] = page_counts.get(cited_page, 0) + 1
        for endpoint in (source, target):
            if endpoint in reached_pages:
                page_counts[endpoint] = page_counts.get(endpoint, 0) + 1

    ranked_pages = sorted(reached_pages, key=lambda node: (-page_counts.get(node, 0), node))
    ranked_pages = ranked_pages[:MAX_PAGES]

    passages = []
    selected_slugs = []
    if ranked_pages:
        retriever = get_retriever()
        scores = retriever.bm25.scores(tokenize(question))
        best: dict[str, tuple[float, int, dict]] = {}
        for index, chunk in enumerate(retriever.chunks):
            slug = chunk["slug"]
            if f"page:{slug}" not in ranked_pages:
                continue
            candidate = (scores[index], -index, chunk)
            if slug not in best or candidate[:2] > best[slug][:2]:
                best[slug] = candidate
        for page_id in ranked_pages:
            slug = page_id.removeprefix("page:")
            if slug not in best:
                continue
            passages.append(f"[{slug}] {best[slug][2]['text']}")
            selected_slugs.append(slug)

    context_parts = []
    if fact_lines:
        context_parts.append("Graph facts:\n" + "\n".join(fact_lines))
    if passages:
        context_parts.append("Relevant passages:\n" + "\n\n".join(passages))
    return "\n\n".join(context_parts), selected_slugs


# --------------------------------------------------------------------------- answer
def answer(question: str, hops: int = 2, hybrid: bool = False) -> dict:
    """GraphRAG answer. hybrid=True also appends the flat-RAG top-4 chunks (graph + text)."""
    g = graph()
    start = seeds(question, g)
    nodes, edges = expand(g, start, hops)
    context, pages = textualize(g, question, nodes, edges)
    if hybrid:
        extra = [c for c in get_retriever().search(question, 4) if c["slug"] not in pages]
        context += "\n\n" + "\n\n".join(f"[{c['slug']}] {c['text']}" for c in extra)
        pages += list(dict.fromkeys(c["slug"] for c in extra))
    return {"answer": generate(question, context), "pages": pages, "seeds": start[:10],
            "subgraph": {"nodes": len(nodes), "edges": len(edges)},
            "context_tokens": llm.approx_tokens(context)}


def related(entity: str, g=None) -> list[str]:
    """Every semantic (llm-layer) edge touching an entity, for exploration in class."""
    g = g or graph()
    key = canon(entity)
    nodes = [n for n, d in g.nodes(data=True) if canon(d.get("label", "")) == key]
    out = []
    for n in nodes:
        for u, v, d in list(g.out_edges(n, data=True)) + list(g.in_edges(n, data=True)):
            if d.get("layer") == "llm":
                out.append(f"{_label(g, u)} -[{d['relation']}]-> {_label(g, v)}  [{d['source']}]")
    return sorted(set(out))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("question", nargs="*")
    ap.add_argument("--related")
    ap.add_argument("--hybrid", action="store_true")
    args = ap.parse_args()
    if args.related:
        print("\n".join(related(args.related)) or "(no semantic edges: did you build with the LLM layer?)")
    else:
        q = " ".join(args.question) or "Can I use the 3D view together with map mode?"
        out = answer(q, hybrid=args.hybrid)
        print(out["answer"], "\n\npages:", ", ".join(out["pages"]))
        print("seeds:", out["seeds"], "| subgraph:", out["subgraph"])
