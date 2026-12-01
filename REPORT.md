# Báo cáo Lab Day 17 — Agent Knowledge Base

**Họ tên:** Lê Hoàng Anh · **MSSV:** 2A202603691  
**Provider / model:** DeepSeek API · `deepseek-chat` (strong và fast)

## 0. Đọc repo

1. Các hệ thống dùng cùng `flat_rag.generate`, cùng system prompt và model strong; chỉ ngữ cảnh được truy xuất thay đổi. `llm.imap` cộng token usage của worker về thread cha bằng `_merge`.
2. Metadata trang gồm `url`, `title`, `section`, `prev`, `next`, `links`, `symbols`, `markdown`. `prev/next` và `links` tạo liên kết đồ thị; `symbols` tạo cạnh `MENTIONS`.
3. Có 13 `single_hop`, 4 `multi_hop`, 3 `cross_component`, 2 `aggregation`, 1 `conflict`, 2 `unanswerable`. Dự đoán flat dễ hụt câu có bằng chứng rải trên nhiều trang và câu cần nêu rõ mâu thuẫn.

## 1. Khám phá corpus

| Section | Trang | Section | Trang |
|---|---:|---|---:|
| about | 5 | basics | 8 |
| best-practices | 7 | examples | 13 |
| features | 12 | graph-nexus | 3 |
| installing | 10 | integrations | 6 |
| site | 1 | timeline-js | 24 |
| timeline-react | 21 | | |

Có 110 trang. Ngắn nhất: `examples-teammessages` (105 ký tự); dài nhất: `graph-nexus-timeline-js-api` (41.246 ký tự). Bộ phát hiện đánh dấu 16 trang gần trùng (Jaccard 5-word shingles, chỉ so khác section). Symbol phổ biến: `Chart.load` (12 trang), `Chart.layout` (10), `Chart.foreground` (8).

Các trang Timeline JS/React có nội dung tương đồng, còn trang API dài chứa nhiều chủ đề. Vì vậy các chunk trùng nhau có thể cạnh tranh thứ hạng, hoặc chunk top-k không chứa đủ bằng chứng cho câu hỏi nhiều phần.

## 2. Chunking, BM25, flat RAG

Đã so top-6 chunk trên năm câu benchmark; số liệu là số trang gold được tìm thấy / tổng gold:

| Câu | Fixed | Heading |
|---|---:|---:|
| q01 — WebGL support | 1/1 | 1/1 |
| q06 — self-links và centrality | 2/2 | 2/2 |
| q09 — open combos và map mode | 1/2 | 1/2 |
| q11 — PDF export dependency conflict | 2/3 | 3/3 |
| q14 — Timeline React migration | 2/2 | 2/2 |

Ở mẫu nhỏ này heading tìm đủ ba nguồn gold của q11, fixed bỏ sót trang PDF Export; cả hai cách đều chỉ tìm một trong hai trang của q09. Breadcrumb đưa tiêu đề/heading vào chunk để BM25 có thêm từ khóa ngữ cảnh. Tokenizer tách dotted API name và camelCase để truy vấn khớp tên đầy đủ lẫn các thành phần.

## 3. Agentic loop

Agentic đạt 98% accuracy với trung bình 2,5 LLM calls/câu, so với flat 1,0; tăng khoảng 1.457 input và 60 output tokens/câu. Trên các câu được kiểm tra, q01, q06, q14 dùng 1 bước judge; q24 dùng 4 bước và vẫn abstain đúng. Benchmark chỉ lưu số bước, không lưu trace từng action nên không thể xác nhận từ artifact này câu nào đã gọi `follow_links`.

## 4. Compiled wiki

Build hoàn tất cho 110 trang, 22 chủ đề; phát hiện 16 trang gần trùng và ghi 32 dòng conflict/caveat. Chi phí index wiki: 22 calls, 66.980 input / 42.091 output tokens, 207 giây LLM, **$0,5549** theo giá cấu hình.

Đã kiểm tra mâu thuẫn PDF trên trang nguồn:
- `graph-nexus-features-pdf-export`: “None. The PDF writer is built into Nexus...”
- `graph-nexus-about-security` và `graph-nexus-integrations-third-party-libraries`: PDF chart export dùng PDFKit, có thể dùng thêm SVG-to-PDFKit.

q11 là conflict duy nhất trong benchmark: wiki được 1,0; các hệ thống còn lại được 0,5 vì trả lời nghiêng về một phía thay vì nêu rõ hai nguồn trái ngược.

## 5. Knowledge graph

Graph build hoàn tất với 1.209 node, 4.668 cạnh. Có 985 triple LLM hợp lệ từ 105 trang nguồn. Phân bố node: Symbol 266, Feature 203, Option 163, Page 110, Value 103, Component 88, Method 70, Library 50, Event 49, Mode 42, Object 54, Section 11.

| Quan hệ | Số cạnh |
|---|---:|
| MENTIONED_IN / RELATED / MENTIONS / MEMBER_OF | 1.370 / 912 / 434 / 415 |
| LINKS_TO / REQUIRES / CONFIGURED_BY / PART_OF | 347 / 321 / 197 / 188 |
| IN_SECTION / NEXT / DEFAULT_IS | 110 / 95 / 90 |
| ALTERNATIVE_TO / IGNORES / INCOMPATIBLE_WITH / REPLACED_BY | 64 / 53 / 47 / 25 |

Ba triple hữu ích đã kiểm tra: `PDF chart export REQUIRES PDFKit`; `centrality metrics IGNORES self links`; `degrees IGNORES self links`. Một triple có vẻ sai ngữ nghĩa nhưng lọt qua kiểm tra: `self links CONFIGURED_BY off` — evidence chỉ nói `off` xác định độ lệch vị trí của self-link, không phải cách bật/cấu hình self-links. Nó qua vì evidence có mặt và quan hệ `CONFIGURED_BY` thuộc ontology; bộ lọc không xác minh sâu ngữ nghĩa quan hệ. Tỷ lệ triple bị loại không được lưu: chỉ các triple đã qua lọc được ghi vào `triples.jsonl`, nên không thể tính phần trăm loại một cách đáng tin.

Chi phí index graph: 110 calls, 140.885 input / 61.494 output tokens, 301,7 giây LLM, **$0,8967** theo giá cấu hình.

## 6. GraphRAG

Với q11, graph chọn 2/3 trang gold (recall 0,667), thiếu `graph-nexus-integrations-third-party-libraries`; câu trả lời không nêu mâu thuẫn, được 0,5. Flat và hybrid lấy đủ ba trang gold (recall 1,0) nhưng cũng chỉ được 0,5. Wiki có recall 0,667 nhưng trả lời được conflict, đạt 1,0. Điều này cho thấy recall tốt không đảm bảo tổng hợp đúng mâu thuẫn. Chưa chạy phép đo tắt hub cut-off nên không kết luận về ảnh hưởng của nó.

## 7. Benchmark

Đủ 6 hệ thống × 25 câu; không có lỗi hệ thống. Bộ test offline: 24 passed. Model chấm là cùng `deepseek-chat` với model tạo câu trả lời.

| System | Accuracy | Gold recall | Latency (s) | Calls | Tokens in/out | Cost/q (USD) | Errors |
|---|---:|---:|---:|---:|---:|---:|---:|
| closed_book | 40% | 0% | 1,65 | 1,0 | 45 / 76 | 0,0008 | 0 |
| flat | 88% | 93% | 1,15 | 1,0 | 1.023 / 87 | 0,0029 | 0 |
| agentic | **98%** | 92% | 2,39 | 2,5 | 2.480 / 147 | 0,0030 | 0 |
| wiki | 68% | 88% | **0,88** | 1,0 | 2.117 / 59 | 0,0048 | 0 |
| graph | 84% | 86% | 1,18 | 1,0 | 2.780 / 78 | 0,0063 | 0 |
| hybrid | 84% | **98%** | 1,70 | 1,0 | 2.971 / 92 | 0,0069 | 0 |

Accuracy theo loại câu:

| Loại (n) | closed_book | flat | agentic | wiki | graph | hybrid |
|---|---:|---:|---:|---:|---:|---:|
| aggregation (2) | 0% | 75% | 100% | 50% | 75% | 75% |
| conflict (1) | 50% | 50% | 50% | 100% | 50% | 50% |
| cross_component (3) | 17% | 33% | 100% | 17% | 67% | 67% |
| multi_hop (4) | 62% | 100% | 100% | 62% | 88% | 75% |
| single_hop (13) | 42% | 100% | 100% | 77% | 88% | 92% |
| unanswerable (2) | 50% | 100% | 100% | 100% | 100% | 100% |

Kiểm tra tay 5 câu agentic q01, q06, q11, q14, q24: đánh giá lần lượt đúng, đúng, một phần, đúng, đúng — khớp điểm benchmark cả 5/5. Đây chỉ là mẫu nhỏ; judge dùng cùng model với generator nên có nguy cơ thiên lệch. q14 cho thấy recall không giải thích hết accuracy: flat lấy đủ hai trang migration (recall 1,0) nhưng vẫn trả “documentation does not cover this” và bị 0 điểm.

Không có điểm hòa vốn chi phí so với flat theo số đo này: wiki tốn `$0,5549 + $0,0048 × N`, graph tốn `$0,8967 + $0,0063 × N`; cả chi phí index lẫn chi phí mỗi câu đều cao hơn flat (`$0,0029 × N`). Đây là ước tính theo `PRICE_*` đã cấu hình (strong 2/10, fast 0,1/0,5 USD trên 1M token), không phải xác nhận bảng giá thực tế của DeepSeek.

Giới hạn: 25 câu, một lượt chạy, một model vừa tạo vừa chấm; kết quả theo loại có nhóm rất nhỏ (đặc biệt conflict chỉ có một câu).

## 8. Khuyến nghị

Với corpus này, chọn **agentic** nếu ưu tiên accuracy: đạt 98%, nổi bật ở cross-component (100%) và giữ mức 100% ở unanswerable, đổi lại latency và số token cao hơn flat. Nếu ưu tiên tốc độ/chi phí cho câu hỏi đơn giản, flat đạt 100% ở single-hop và rẻ hơn mỗi câu. Không chọn wiki/graph chỉ vì đã tốn chi phí index: trong lần đo này chúng chưa vượt flat về accuracy hoặc chi phí; hybrid tăng recall nhưng không tăng accuracy.
