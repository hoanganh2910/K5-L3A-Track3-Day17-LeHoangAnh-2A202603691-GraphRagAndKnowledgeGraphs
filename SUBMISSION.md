# Nộp bài Day 17 · Track 3

Mỗi học viên nộp repo của mình trên GitHub. Xem [rubric](Rubric.md) để biết điều kiện chấm.

## Tên repo

Dùng mẫu `K5-L3-Track3-DAY17-HoVaTen-MSSV-AgentKnowledgeBase`.

Thay `HoVaTen` và `MSSV` bằng thông tin của bạn. Viết họ tên không dấu, không khoảng trắng.

Ví dụ `K5-L3-Track3-DAY17-NguyenVanAn-20241234-AgentKnowledgeBase`.

## Tạo repo cá nhân và trỏ `origin` về đó

Bạn clone repo Student của lớp, nên `origin` ban đầu trỏ về `VinUni-AI20k/...-Student`. **Không đẩy bài lên repo đó.** Làm một lần trước khi nộp:

1. Tạo repo trống trên tài khoản GitHub của bạn với tên theo mẫu trên (không chọn thêm README, `.gitignore` hay license).
2. Đổi `origin` sang repo mới và kiểm lại:

   ```bash
   git remote rename origin upstream
   git remote add origin https://github.com/<tai-khoan-cua-ban>/K5-L3-Track3-DAY17-HoVaTen-MSSV-AgentKnowledgeBase.git
   git remote -v
   ```

   Nếu đã cài và đăng nhập [GitHub CLI](https://cli.github.com/), có thể làm gộp hai bước: `git remote rename origin upstream` rồi `gh repo create K5-L3-Track3-DAY17-HoVaTen-MSSV-AgentKnowledgeBase --private --source . --remote origin`.

`upstream` vẫn giữ repo của lớp để bạn `git pull upstream main` khi coach cập nhật lab.

## Tệp cần nộp

| Tệp | Cách chuẩn bị |
|---|---|
| `kb/*.py` | Code đã làm mọi TODO (Part 2–7). `pytest -q` phải pass. |
| `out/benchmark.md` | Chạy `python -m kb.benchmark` (đủ 6 hệ thống × 25 câu), file tự sinh. |
| `out/index_costs.json` | Tự sinh khi chạy `kb.compile_wiki` và `kb.graph_build` bản đầy đủ. |
| `REPORT.md` | Sao chép [mẫu báo cáo](REPORT_TEMPLATE.md), điền kết quả, lưu ở gốc repo (≤ 4 trang). |

**Không nộp:** `.env`, `out/cache/`, `out/graph.*`, `data/wiki/`. `.gitignore` đã chặn sẵn các tệp này; đừng dùng `git add -f` với chúng.

## Kiểm tra, đẩy và gửi link

1. Kiểm tra `git remote -v`: `origin` phải là repo cá nhân của bạn, không phải `VinUni-AI20k/...-Student`.
2. Chạy `pytest -q` lần cuối. Mở `out/benchmark.md` để chắc có đủ 6 hàng hệ thống.
3. Từ gốc repo, stage và đẩy:

   ```bash
   git add -- kb out/benchmark.md out/index_costs.json REPORT.md
   git diff --cached --name-only
   git commit -m "Nộp lab Day 17"
   git push -u origin HEAD
   ```

   Danh sách in ra **không được** có `.env` hay `out/cache/`. Nếu có, `git restore --staged <tệp>` trước khi commit.
4. Mở repo trên GitHub để kiểm đủ tệp đã lên. Gửi URL repo vào kênh nhận bài Day 17 do Key Coach thông báo cho lớp. Nếu repo riêng tư, làm theo hướng dẫn cấp quyền xem bài của lớp.

## Hạn nộp

Hạn mặc định là **23:59 ngày làm lab, giờ Việt Nam (ICT, UTC+7)**. Nếu Key Coach thông báo hạn riêng, dùng mốc của lớp.
