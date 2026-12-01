# Lab 17 — Hints

Gợi ý được chia cấp. Mở **Hint 1** trước; chỉ mở cấp tiếp theo nếu vẫn kẹt sau ~10 phút.
Hint 3 gần với code. Dùng nó không bị trừ điểm, nhưng bạn học được ít hơn.

---

## Part 1 — Khám phá corpus

<details><summary>Hint 1 — Đọc metadata thay vì đọc markdown</summary>

`kb.crawl.load_pages()` trả về list dict đã parse sẵn front-matter: `slug`, `title`, `section`, `links`, `symbols`, `markdown`. Thống kê theo `section` và `len(markdown)` là đủ cho câu hỏi đầu.
</details>

<details><summary>Hint 2 — Đếm trang gần trùng</summary>

Không cần LLM. So bộ từ (hoặc shingle 5 từ) của hai trang bằng Jaccard. Bạn sẽ dùng lại đúng ý tưởng này ở Part 4b.
</details>

<details><summary>Hint 3 — Symbol phổ biến</summary>

```python
from collections import Counter
from kb.crawl import load_pages
c = Counter(s for p in load_pages() for s in set(p["symbols"]))
print(c.most_common(15))
```
</details>

---

## Part 2 — Chunking, BM25, RRF

<details><summary>Hint 1 — heading_chunks: một biến trạng thái cho code fence</summary>

Duyệt từng dòng. Giữ `in_code` (đảo khi gặp dòng bắt đầu bằng ```` ``` ````). Chỉ khi `not in_code` mới thử khớp `_HEADING`. Dòng `# comment` trong code JS/bash không được mở section mới.
</details>

<details><summary>Hint 2 — Breadcrumb là một stack</summary>

Giữ `path = [(level, text), ...]`. Gặp heading cấp `n`: *flush* section hiện tại, bỏ khỏi stack mọi mục có `level >= n`, rồi push `(n, text)`. H1 là tiêu đề trang, không đưa vào stack. Breadcrumb = `" > ".join([title] + [t for _, t in path])`.
</details>

<details><summary>Hint 3 — BM25 và RRF</summary>

```python
# BM25.scores
for q in set(query):
    idf = self.idf.get(q)
    if idf is None: continue
    for i, tf in enumerate(self.tf):
        f = tf.get(q, 0)
        if f:
            out[i] += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * self.len[i] / self.avgdl))
# rrf
for ranking in rankings:
    for rank, doc in enumerate(ranking, start=1):
        fused[doc] = fused.get(doc, 0) + 1 / (k + rank)
```
</details>

---

## Part 3 — Agentic loop

<details><summary>Hint 1 — Judge không bao giờ được làm sập loop</summary>

LLM có thể trả prose, code fence, JSON thiếu khoá, hoặc `action` lạ. Dùng `llm.parse_json(text, default={})`, rồi chuẩn hoá: `action` không thuộc `TOOLS` hoặc `"answer"` → coi như `"answer"`; `sufficient` ép về `bool`; `arg` ép về `str`.
</details>

<details><summary>Hint 2 — Prompt cho judge cần lịch sử</summary>

Nếu không đưa các hành động trước đó vào prompt, judge sẽ đề xuất lại đúng câu search cũ. Liệt kê `history` (action + arg) và các `slug` đã có trong evidence; yêu cầu judge *không lặp lại*.
</details>

<details><summary>Hint 3 — Ba điều kiện dừng</summary>

```python
for _ in range(max_steps):
    v = judge(question, evidence, trace); trace.append(v)
    if v["action"] == "answer" or not v["arg"]:
        break                                   # (1) đủ
    new = [it for it in TOOLS[v["action"]](v["arg"]) if it["id"] not in evidence]
    if not new:
        break                                   # (2) kẹt
    evidence.update({it["id"]: it for it in new})
# (3) hết max_steps → vẫn generate, ghi lại sufficient=False
```
Nhớ cắt evidence theo `MAX_EVIDENCE_CHARS` khi tạo context.
</details>

---

## Part 4 — Compiled wiki

<details><summary>Hint 1 — Topic là tập đóng</summary>

Model nhỏ hay bịa topic (`"pdf"`, `"Export"`, `"rendering-webgl"`). Lọc `[t for t in topics if t in TOPICS]`. Không lọc thì Part 4c tạo ra hàng chục trang wiki rác.
</details>

<details><summary>Hint 2 — Near-duplicate: chỉ so khác section</summary>

Hai trang cùng section (ví dụ hai trang "Basics") có thể chung nhiều câu khuôn mẫu. Bản sao thật nằm ở section khác: `timeline-react-*` ↔ `timeline-js-*`. Chọn trang có slug "chuẩn" hơn làm bản gốc và trả về `{bản_sao: bản_gốc}`.
</details>

<details><summary>Hint 3 — Định dạng facts để model thấy được mâu thuẫn</summary>

Mâu thuẫn chỉ lộ ra khi cùng một chủ đề có facts từ **nhiều nguồn** đặt cạnh nhau, mỗi dòng gắn `[slug]`:
```
[graph-nexus-features-pdf-export] PDF export has no dependencies; the writer is built in.
[graph-nexus-about-security] PDF export uses PDFKit ...
```
Đưa cả `related_facts` (facts của trang khác có nhắc tới chủ đề) vào prompt. `COMPILE_SYSTEM` đã yêu cầu dòng `CONFLICT:`.
</details>

---

## Part 5 — Knowledge graph

<details><summary>Hint 1 — Lớp deterministic: đặt ID có tiền tố</summary>

`page:<slug>`, `section:<name>`, `sym:<symbol>`, `obj:<object>` (ví dụ `chart` từ `chart.layout`). Tiền tố tránh va chạm khi một symbol trùng tên một slug. `MEMBER_OF` nối `sym:chart.layout` → `obj:chart`.
</details>

<details><summary>Hint 2 — Evidence phải có trong trang</summary>

LLM sẽ bịa quan hệ nghe hợp lý. Mỗi triple phải có `evidence` là một trích dẫn; `evidence_ok(evidence, page_text)` (cho sẵn) chấp nhận khớp chuỗi con hoặc ≥ 70% từ trùng. Đồng thời kiểm tra `relation in RELATIONS` và cả hai `type in ENTITY_TYPES`.
</details>

<details><summary>Hint 3 — RELATED từ hàng xóm chung</summary>

```python
# 1) MENTIONED_IN: every endpoint of an llm edge -> the page it came from (d["source"])
# 2) concepts[page] = targets of its MENTIONS edges  ∪  sources of MENTIONED_IN edges into it
pages = sorted(concepts)
for i, a in enumerate(pages):
    for b in pages[i + 1:]:
        w = len(concepts[a] & concepts[b])
        if w >= min_shared:
            g.add_edge(a, b, relation="RELATED", layer="derived", weight=w, source="derived")
            g.add_edge(b, a, relation="RELATED", layer="derived", weight=w, source="derived")
```
Nhờ bước (2) lớp derived vẫn có `RELATED` khi chạy `--no-llm` (chỉ dựa trên `MENTIONS`).
</details>

---

<details><summary>Hint 4 (nâng cao) — SIMILAR_TO từ đồng xuất hiện</summary>

```python
# pages(x) = {u for u -MENTIONS-> x}  ∪  {p for x -MENTIONED_IN-> p}
# group nodes by g.nodes[x]["type"], keep those with len(pages(x)) >= min_pages
# for each pair (a, b) in a group: jac = |pages(a) & pages(b)| / |pages(a) | pages(b)|
# jac >= min_jaccard -> add SIMILAR_TO both directions, layer="similar", weight=round(jac, 2)
```

Bạn sẽ thấy những cặp như `Chart.arrange ~ Combo.close`: hai symbol cùng xuất hiện trên một trang liệt kê API chứ không hề giống nhau. Đó là giới hạn của tín hiệu đồng xuất hiện; hãy đo precision trước khi đưa cạnh này vào GraphRAG.
</details>

## Part 6 — GraphRAG

<details><summary>Hint 1 — Khớp nhãn dài trước</summary>

Sắp nhãn node theo độ dài giảm dần rồi tìm trong câu hỏi đã `canon()`. Nếu khớp `map` trước `map mode` bạn sẽ seed sai. Thêm 2–3 trang BM25 để không mất câu hỏi không nêu tên thực thể.
</details>

<details><summary>Hint 2 — Đi cả hai chiều, nhưng dừng ở hub</summary>

`MENTIONS` đi từ trang → symbol; nếu chỉ đi `out_edges` từ một symbol bạn không bao giờ quay lại được trang. Dùng `g.out_edges(n) + g.in_edges(n)`. Node có `g.degree(n) > HUB_DEGREE` (ví dụ `obj:chart`, `page:site`) được *thăm* nhưng không *mở rộng tiếp*, trừ khi nó là seed.
</details>

<details><summary>Hint 3 — Văn bản hoá</summary>

Chỉ giữ cạnh có ý nghĩa (lớp `llm`, `RELATED`, `LINKS_TO`, `MENTIONS`), xếp theo `_edge_score` (cho sẵn: lớp llm, trọng số, từ trùng câu hỏi). Mỗi fact một dòng: `label(u) -[RELATION]-> label(v)   [source] "evidence"`. Sau đó gom trang xuất hiện nhiều nhất trong các fact, lấy `MAX_PAGES` trang và gắn chunk BM25 tốt nhất của mỗi trang cho câu hỏi.
</details>

---

## Part 7 — Benchmark

<details><summary>Hint 1 — Recall không có gold</summary>

Trả `None`, không phải `0` hay `1`: câu unanswerable không có trang đúng, tính vào trung bình sẽ làm lệch. `_mean()` trong report đã bỏ qua `None`.
</details>

<details><summary>Hint 2 — Shortcut trước khi gọi judge</summary>

Nếu `q["type"] == "unanswerable"` và câu trả lời (lowercase) chứa `ABSTAIN` → điểm 1, khỏi tốn lời gọi. Mọi trường hợp khác mới gọi `llm.chat(..., system=JUDGE_SYSTEM, tier="strong")`.
</details>

<details><summary>Hint 3 — Kẹp điểm</summary>

Judge có thể trả `"1"`, `0.7`, `null`, hoặc không có JSON. `float()` trong `try`, mặc định 0, rồi `min((0, 0.5, 1), key=lambda a: abs(a - s))`.
</details>
