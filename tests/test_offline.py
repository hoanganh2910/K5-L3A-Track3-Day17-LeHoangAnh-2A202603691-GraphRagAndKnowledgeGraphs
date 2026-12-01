"""Offline checks: no API key, no network. Run with `pytest -q`.

The LLM is replaced by a stub (LLM_PROVIDER=stub + llm.STUB), so these tests check YOUR logic
(parsing, chunking, ranking, the agent loop, graph construction, metrics), not model quality.
"""
from __future__ import annotations

import json
import sys
from types import SimpleNamespace

import networkx as nx
import pytest

from kb import llm


@pytest.fixture(autouse=True)
def stub_llm(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "stub")
    monkeypatch.setattr(llm, "STUB", lambda system, prompt: "STUB")
    llm.reset_usage()
    yield


def page(slug, title, md, links=(), symbols=(), section="basics", nxt=""):
    return {"slug": slug, "title": title, "section": section, "markdown": md,
            "links": list(links), "symbols": list(symbols), "next": nxt}


# ------------------------------------------------------------------ Part 1-2: helpers, chunking, BM25
def test_parse_json_handles_fences_and_prose():
    assert llm.parse_json('Sure!\n```json\n{"a": [1, 2]}\n```') == {"a": [1, 2]}
    assert llm.parse_json('[{"x": 1}] trailing') == [{"x": 1}]
    assert llm.parse_json("no json here", default={}) == {}


def test_deepseek_provider_uses_configured_credentials_and_endpoint(monkeypatch):
    observed = {}

    class FakeClient:
        def __init__(self, **kwargs):
            observed["client"] = kwargs
            self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

        def create(self, **kwargs):
            observed["request"] = kwargs
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content="answer"))],
                usage=SimpleNamespace(prompt_tokens=7, completion_tokens=3),
            )

    monkeypatch.setitem(sys.modules, "openai", SimpleNamespace(OpenAI=FakeClient))
    monkeypatch.setenv("DEEPSEEK_API_KEY", "test-key")
    monkeypatch.setenv("DEEPSEEK_BASE_URL", "https://example.deepseek.local/")

    assert llm._deepseek("deepseek-chat", "system", "prompt", 123) == ("answer", 7, 3)
    assert observed["client"] == {
        "api_key": "test-key",
        "base_url": "https://example.deepseek.local",
    }
    assert observed["request"]["model"] == "deepseek-chat"
    assert observed["request"]["max_tokens"] == 123


def test_llm_cache_writes_unicode_as_utf8(tmp_path, monkeypatch):
    cache_file = tmp_path / "llm_cache.jsonl"
    monkeypatch.setattr(llm, "_CACHE_FILE", cache_file)
    monkeypatch.setattr(llm, "_cache", None)
    monkeypatch.setenv("LLM_PROVIDER", "deepseek")
    monkeypatch.setitem(
        llm._PROVIDERS,
        "deepseek",
        lambda model, system, prompt, max_tokens: ("WebGL hỗ trợ → đã xác nhận", 5, 4),
    )

    assert llm.chat("check", use_cache=True) == "WebGL hỗ trợ → đã xác nhận"
    assert "WebGL hỗ trợ → đã xác nhận" in cache_file.read_text(encoding="utf-8")


def test_llm_cache_migrates_legacy_windows_encoding(tmp_path, monkeypatch):
    cache_file = tmp_path / "llm_cache.jsonl"
    row = {"key": "legacy", "text": "old ± answer", "in": 1, "out": 1, "sec": 0.1}
    cache_file.write_bytes((json.dumps(row, ensure_ascii=False) + "\n").encode("cp1252"))
    monkeypatch.setattr(llm, "_CACHE_FILE", cache_file)
    monkeypatch.setattr(llm, "_cache", None)

    assert llm._load_cache()["legacy"]["text"] == "old ± answer"
    assert json.loads(cache_file.read_text(encoding="utf-8"))["text"] == "old ± answer"


def test_tokenize_splits_api_names():
    from kb.retriever import tokenize
    toks = tokenize("GraphNexus.webGLSupport() returns")
    for t in ("graphnexus.webglsupport", "graphnexus", "webglsupport", "web", "gl", "support", "returns"):
        assert t in toks


def test_heading_chunks_breadcrumbs_and_code_fences():
    from kb.chunking import heading_chunks
    md = ("# Map mode\n\nIntro text.\n\n## Setup\n\nCall chart.map().\n\n```js\n# not a heading\nchart.map();\n```\n\n"
          "### Tiles\n\nUse a tile server.\n\n## Empty\n\n")
    chunks = heading_chunks(page("p", "Map mode", md))
    crumbs = [c["breadcrumb"] for c in chunks]
    assert crumbs == ["Map mode", "Map mode > Setup", "Map mode > Setup > Tiles"]
    assert "# not a heading" in chunks[1]["text"]                  # stayed inside its section
    assert chunks[2]["text"].startswith("Map mode > Setup > Tiles\n\n")
    long = heading_chunks(page("q", "Long", "## A\n\n" + "\n\n".join(["word " * 100] * 10)), max_chars=1200)
    assert len(long) > 1 and all(c["breadcrumb"] == "Long > A" for c in long)


def test_bm25_prefers_matching_short_doc():
    from kb.retriever import BM25
    bm = BM25([["webgl", "support", "check"], ["canvas", "render"], ["webgl"] + ["filler"] * 50])
    s = bm.scores(["webgl", "support"])
    assert s[0] > s[2] > s[1] == 0.0
    assert bm.scores(["unknown"]) == [0.0, 0.0, 0.0]


def test_rrf_fuses_rankings():
    from kb.retriever import rrf
    fused = rrf([[1, 2, 3], [3, 1, 4]], k=60)
    ids = [i for i, _ in fused]
    assert ids[0] == 1 and set(ids) == {1, 2, 3, 4}
    assert fused[0][1] == pytest.approx(1 / 61 + 1 / 62)


def test_heading_retrieval_on_real_corpus():
    from kb.retriever import get_retriever
    hits = get_retriever("heading").search("How do I check WebGL support?", 5)
    assert any("webgl" in h["slug"] for h in hits[:3])


# ------------------------------------------------------------------ Part 3: agentic loop
def test_judge_falls_back_on_garbage(monkeypatch):
    from kb import agentic_rag
    monkeypatch.setattr(llm, "STUB", lambda s, p: "I think we should search more")
    v = agentic_rag.judge("q?", {}, [])
    assert set(v) >= {"sufficient", "missing", "action", "arg"}
    assert v["action"] in ("answer", "search", "open_page", "follow_links")
    monkeypatch.setattr(llm, "STUB", lambda s, p: '{"sufficient": true, "action": "search", "arg": "x"}')
    assert agentic_rag.judge("q?", {}, [])["action"] == "answer"  # sufficient forces answer


def test_agentic_loop_follows_judge(monkeypatch):
    from kb import agentic_rag
    calls = {"judge": 0}

    def stub(system, prompt):
        if system == agentic_rag.JUDGE_SYSTEM:
            calls["judge"] += 1
            if calls["judge"] == 1:
                return '{"sufficient": false, "missing": "map mode part", "action": "search", "arg": "map mode 3D"}'
            return '{"sufficient": true, "missing": "", "action": "answer", "arg": ""}'
        return "ANSWER"

    monkeypatch.setattr(llm, "STUB", stub)
    out = agentic_rag.answer("Can I use the 3D view together with map mode?", max_steps=4)
    assert out["answer"] == "ANSWER"
    assert out["steps"] == 2 and out["sufficient"] is True
    assert out["trace"][0]["action"] == "search" and out["trace"][0]["added"]
    assert len(out["pages"]) >= 2


def test_agentic_loop_stops_when_stuck(monkeypatch):
    from kb import agentic_rag
    monkeypatch.setattr(llm, "STUB", lambda s, p: '{"sufficient": false, "action": "open_page", "arg": "no-such-page"}'
                        if s == agentic_rag.JUDGE_SYSTEM else "ANSWER")
    out = agentic_rag.answer("anything", max_steps=4)
    assert out["steps"] == 1 and out["sufficient"] is False


# ------------------------------------------------------------------ Part 4: wiki
def test_near_duplicates_cross_section_only():
    from kb.compile_wiki import find_near_duplicates
    text = " ".join(f"word{i}" for i in range(300))
    pages = [page("timeline-js-a", "A", text, section="timeline-js"),
             page("timeline-react-a", "A", text + " react extra", section="timeline-react"),
             page("timeline-js-b", "B", text, section="timeline-js"),            # same section: ignore
             page("other", "C", "completely different content " * 50, section="basics")]
    dup = find_near_duplicates(pages)
    assert dup.get("timeline-react-a") in ("timeline-js-a", "timeline-js-b")
    assert "other" not in dup
    assert dup.get("timeline-js-a") != "timeline-js-b" and dup.get("timeline-js-b") != "timeline-js-a"


def test_page_notes_restricts_topics(monkeypatch):
    from kb import compile_wiki
    monkeypatch.setattr(llm, "STUB", lambda s, p: json.dumps(
        {"summary": "s", "topics": ["rendering", "not-a-topic"], "facts": ["f1", "f2"]}))
    notes = compile_wiki.page_notes(page("p", "P", "text"))
    assert all(t in compile_wiki.TOPICS for t in notes["topics"]) and notes["facts"]


def test_enrich_migrates_legacy_windows_notes(tmp_path, monkeypatch):
    from kb import compile_wiki
    notes_file = tmp_path / "page_notes.json"
    legacy = {"old-page": {"summary": "option ±", "topics": ["examples"], "facts": ["supports ±"]}}
    notes_file.write_bytes(json.dumps(legacy, ensure_ascii=False).encode("cp1252"))
    monkeypatch.setattr(compile_wiki, "NOTES_FILE", notes_file)

    assert compile_wiki.enrich([]) == {}
    assert json.loads(notes_file.read_text(encoding="utf-8")) == legacy


# ------------------------------------------------------------------ Part 5: knowledge graph
def _mini_pages():
    return [page("a", "Page A", "Chart.load must be called first.", links=["b"], symbols=["Chart.load", "Chart.layout"], nxt="b"),
            page("b", "Page B", "Layout ignores fixed nodes.", links=["a", "missing"], symbols=["Chart.load", "Chart.layout"]),
            page("c", "Page C", "Unrelated.", section="api")]


def test_deterministic_layer():
    from kb.graph_build import deterministic_layer
    g = nx.MultiDiGraph()
    deterministic_layer(g, _mini_pages())
    rels = {(u, v, d["relation"]) for u, v, d in g.edges(data=True)}
    assert ("page:a", "section:basics", "IN_SECTION") in rels
    assert ("page:a", "page:b", "NEXT") in rels and ("page:a", "page:b", "LINKS_TO") in rels
    assert not any(v == "page:missing" for _, v, _ in rels)
    assert ("page:a", "sym:Chart.load", "MENTIONS") in rels
    assert ("sym:Chart.load", "obj:Chart", "MEMBER_OF") in rels
    assert g.nodes["sym:Chart.load"]["type"] == "Symbol"
    assert all(d["layer"] == "deterministic" for *_, d in g.edges(data=True))


def test_extract_triples_validates(monkeypatch):
    from kb.graph_build import extract_triples
    triples = [
        {"head": "chart.layout", "head_type": "Method", "relation": "REQUIRES", "tail": "chart.load",
         "tail_type": "Method", "evidence": "Chart.load must be called first."},
        {"head": "x", "head_type": "Feature", "relation": "LOVES", "tail": "y", "tail_type": "Feature",
         "evidence": "Chart.load must be called first."},                           # relation not in ontology
        {"head": "pdf", "head_type": "Feature", "relation": "REQUIRES", "tail": "pdfkit", "tail_type": "Library",
         "evidence": "PDF export uses PDFKit under the hood."},                       # quote not on the page
    ]
    monkeypatch.setattr(llm, "STUB", lambda s, p: "```json\n" + json.dumps(triples) + "\n```")
    out = extract_triples(_mini_pages()[0])
    assert len(out) == 1 and out[0]["relation"] == "REQUIRES" and out[0]["source"] == "a"


def test_derived_layer_related_and_mentioned_in():
    from kb.graph_build import derived_layer, deterministic_layer
    g = nx.MultiDiGraph()
    deterministic_layer(g, _mini_pages())
    g.add_node("ent:fixed nodes", type="Feature", label="fixed nodes")
    g.add_edge("sym:Chart.layout", "ent:fixed nodes", relation="IGNORES", layer="llm", source="b", evidence="...")
    derived_layer(g, min_shared=2)
    rels = {(u, v, d["relation"]) for u, v, d in g.edges(data=True)}
    assert ("page:a", "page:b", "RELATED") in rels and ("page:b", "page:a", "RELATED") in rels
    assert ("ent:fixed nodes", "page:b", "MENTIONED_IN") in rels
    assert not any(r == "RELATED" and "page:c" in (u, v) for u, v, r in rels)



def test_save_load_keeps_edge_source(tmp_path, monkeypatch):
    from kb import config, graph_build
    monkeypatch.setattr(config, "OUT", tmp_path)
    g = nx.MultiDiGraph()
    g.add_edge("sym:Chart.layout", "ent:fixed nodes", relation="IGNORES", layer="llm", source="b", evidence="...")
    graph_build.save(g)
    (u, v, d), = graph_build.load().edges(data=True)
    assert (u, v, d["source"], d["relation"]) == ("sym:Chart.layout", "ent:fixed nodes", "b", "IGNORES")

# ------------------------------------------------------------------ Part 6: GraphRAG
def test_expand_respects_hops_and_skips_structure():
    from kb.graph_rag import expand
    g = nx.MultiDiGraph()
    g.add_edge("s", "a", relation="REQUIRES", layer="llm")
    g.add_edge("a", "b", relation="REQUIRES", layer="llm")
    g.add_edge("b", "c", relation="REQUIRES", layer="llm")
    g.add_edge("x", "s", relation="ALTERNATIVE_TO", layer="llm")          # incoming edge counts
    g.add_edge("s", "sec", relation="IN_SECTION", layer="deterministic")  # structural: skipped
    nodes, edges = expand(g, ["s"], hops=2)
    assert nodes == {"s", "a", "b", "x"}
    assert all(d["relation"] != "IN_SECTION" for *_, d in edges)


def test_expand_does_not_walk_through_hubs():
    from kb import graph_rag
    g = nx.MultiDiGraph()
    g.add_edge("s", "hub", relation="RELATED")
    for i in range(graph_rag.HUB_DEGREE + 5):
        g.add_edge("hub", f"n{i}", relation="RELATED")
    nodes, _ = graph_rag.expand(g, ["s"], hops=2)
    assert "hub" in nodes and "n0" not in nodes


# ------------------------------------------------------------------ Part 7: benchmark
def test_page_recall():
    from kb.benchmark import page_recall
    assert page_recall(["a", "b"], ["a", "c"]) == 0.5
    assert page_recall([], []) is None


def test_judge_abstention_and_clamp(monkeypatch):
    from kb import benchmark
    q = {"id": "q", "type": "unanswerable", "question": "?", "expected": "not covered"}
    assert benchmark.judge(q, "The documentation does not cover this.")["score"] == 1.0
    monkeypatch.setattr(llm, "STUB", lambda s, p: '{"score": 0.7, "reason": "meh"}')
    assert benchmark.judge({**q, "type": "single_hop"}, "something")["score"] == 0.5
    monkeypatch.setattr(llm, "STUB", lambda s, p: "garbage")
    assert benchmark.judge({**q, "type": "single_hop"}, "something")["score"] == 0.0


def test_questions_file_is_consistent():
    from kb.benchmark import load_questions
    from kb.crawl import load_pages
    slugs = {p["slug"] for p in load_pages()}
    qs = load_questions()
    assert len({q["id"] for q in qs}) == len(qs) >= 20
    for q in qs:
        assert all(s in slugs for s in q["gold_pages"]), q["id"]
        assert bool(q["gold_pages"]) == (q["type"] != "unanswerable"), q["id"]
