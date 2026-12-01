# Rubric Day 17 · Track 3 — Agent Knowledge Base

Thang điểm **100**, cộng tối đa **+10** bonus. Xem [hướng dẫn nộp bài](SUBMISSION.md) để biết cần nộp gì.

## Điều kiện để được chấm

Bài chỉ được chấm khi đủ cả bốn điều kiện:

1. Repo cá nhân đúng mẫu tên trong [SUBMISSION.md](SUBMISSION.md), coach mở xem được.
2. Có `REPORT.md` ở gốc repo, viết theo [mẫu](REPORT_TEMPLATE.md).
3. Có `out/benchmark.md` sinh từ `python -m kb.benchmark` của chính bạn (không chép số liệu của người khác).
4. Không có `.env`, API key hay token nào trong repo, kể cả trong lịch sử commit.

Thiếu điều kiện 1–3: bài được giữ lại (xem cuối trang). Vi phạm điều kiện 4: trừ 20 điểm và phải thu hồi key ngay.

## Điểm cơ bản (100)

| Hạng mục | Điểm | Tiêu chí đạt điểm tối đa |
|---|---|---|
| Part 1 — Khám phá corpus | 5 | Số liệu đúng (trang/section, dài nhất/ngắn nhất, symbol phổ biến); nhận xét chỉ ra trùng lặp và thông tin rải nhiều trang |
| Part 2 — Chunking, BM25, RRF, flat RAG | 15 | Test pass (8); so sánh `fixed_chunks` với `heading_chunks` có số liệu trên ≥ 5 câu (5); giải thích vai trò breadcrumb và tokenizer (2) |
| Part 3 — Agentic loop | 15 | Judge parse an toàn và có fallback (5); loop dừng đúng 3 điều kiện (6); trace 3 câu và phân tích chi phí so với flat (4) |
| Part 4 — Compiled wiki | 15 | Lọc topic và near-duplicate đúng (6); trang wiki có trích nguồn `[slug]` (5); tìm ra và kiểm chứng mâu thuẫn PDF trên trang gốc (4) |
| Part 5 — Knowledge graph | 15 | Lớp deterministic đúng (5); trích triple có kiểm ontology và evidence (6); lớp derived, thống kê theo loại/lớp, ví dụ triple sai lọt lưới (4) |
| Part 6 — GraphRAG | 10 | Seed và expand có hub cut-off (6); textualize có nguồn, phân tích q11 (4) |
| Part 7 — Benchmark và báo cáo | 20 | `page_recall` và `judge` đúng (5); chạy đủ 6 hệ thống × 25 câu (5); phân tích theo loại câu có dẫn chứng (5); điểm hoà vốn và kiểm tra tay 5 câu của judge (5) |
| Chất lượng code và test | 5 | Không phá test có sẵn, không hard-code đáp án, commit sạch |

Phần "test pass" chấm bằng `pytest -q` trên repo của bạn. Phần còn lại chấm trên `REPORT.md`: **chấm chất lượng phân tích, không chấm việc hệ thống nào thắng.** Kết luận "flat RAG là đủ cho corpus này" vẫn được điểm tối đa nếu có số liệu đỡ.

## Bonus (tối đa +10)

| Bonus | Điểm | Điều kiện |
|---|---|---|
| Graph thắng có lý do | +5 | `graph` hoặc `hybrid` hơn `flat` ≥ 15 điểm phần trăm trên nhóm `multi_hop + cross_component + conflict`, kèm giải thích bằng câu cụ thể |
| Global summaries | +5 | Thêm tóm tắt cộng đồng kiểu GraphRAG (ví dụ Louvain, tóm tắt từng cộng đồng) và đo trên câu `aggregation` (tham khảo Global search của Microsoft GraphRAG, arXiv:2404.16130) |

Các stretch goal khác trong README (router, `SIMILAR_TO`, entity resolution, …) không cộng điểm riêng, nhưng số liệu đo được có thể dùng làm bằng chứng cho phần phân tích trong `REPORT.md`.

## Trừ điểm

| Vi phạm | Điểm |
|---|---|
| API key, token hoặc `.env` trong repo | −20 |
| Sửa `data/questions.json` hoặc test để "pass" | −15 |

## Ví dụ tính điểm

Một bài làm đủ Part 1–7, test pass, nhưng Checkpoint 7 thiếu phần hoà vốn và không kiểm tra tay judge:
100 − 5 (Part 7, mục hoà vốn + judge) = **95**. Nếu thêm global summaries có đo trên câu `aggregation`: 95 + 5 = **100**.

## Bài bị giữ lại

Bài thiếu điều kiện 1–3 không bị chấm 0 ngay: coach báo lại cho bạn, bạn có 24 giờ để bổ sung. Sau thời hạn đó, phần thiếu được tính 0.

## Để có điểm tốt

- Chạy thử nhỏ (`--limit`, `--ids`) trước khi chạy đủ, để không đốt tiền vào bug.
- Mỗi nhận định trong báo cáo dẫn về một con số hoặc một câu hỏi cụ thể (ví dụ "q11: flat chọn một phía").
- Nói rõ giới hạn: 25 câu, một lần chạy, judge cùng model với generator.
