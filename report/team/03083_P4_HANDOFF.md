# Bàn giao Day 25 · Nguyễn Thanh Quang (P4)

**Người nhận:** Lead Đặng Anh Tuyền (P1)
**MSSV:** 2A202603083
**Nhánh:** `ThanhQuang` · **PR:** #1 (Draft)

## Phạm vi

P4 cung cấp QC assistant, hàng chờ deterministic gắn hash dữ liệu, đối chiếu annotation CVAT, tổng hợp QC đã được reviewer xác nhận, cập nhật bằng chứng cho `decision.md`/`TK-2.md`, và làm mới workbook dùng mẫu đã commit.

## Các bảo vệ hiện có

- Chỉ nhận sáu `ket-qua/lo<n>_fixed.json` do P2 cung cấp. `batch_report_sau_sua.json` phải bằng kết quả chạy lại `src/batch_checks.py` trên đúng sáu file cuối và LiDAR cục bộ; schema hợp lệ riêng lẻ không đủ.
- Hàng chờ chính thức chỉ hợp lệ khi pipeline P2 sẵn sàng, manifest/hash khớp và từng identity theo đúng thứ tự deterministic sample. Có mỗi `qc.csv` không bật review chính thức.
- Task CVAT phải khớp chính xác `D25-<mã nhóm>-<lô>` trong `TEAM.md`; mapping task trùng/thiếu hoặc job không duy nhất cho frame bị chặn. Không dùng ID mặc định.
- So phiên bản annotation gồm frame, `pp_id`, class, hình học, `pp_score`, `warn` và `occluded`. Reviewer chỉ ghi xác nhận khi mapping và phiên bản cùng khớp.
- Session review được ghim bằng hash sáu file cuối; session cũ không hiển thị sau khi hash thay đổi.
- QC hoàn tất và checkpoint toàn nhóm là hai trạng thái riêng. `qc_complete` không tuyên bố checkpoint nhóm đạt; `group_checkpoint_complete` chỉ true khi validator chính thức return 0.
- Phần tổng hợp trong `decision.md` ghi bằng chứng audit, số fix đã recheck, kết quả report P2 và review QC theo mã/mức. Gợi ý thống kê không tự thành verdict.
- Workbook dùng `ket-qua/P4_QC_workbook.xlsx` đã commit và `scripts/build_workbook.py`; không cần `local/p4/build_workbook.py` hoặc CSV cục bộ bị ignore.

## Chạy trên clone

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts\p4_qc_assistant.py
python scripts\p4_finalize.py
```

Cần nhận sáu file final, report P2 đồng bộ, package dữ liệu cục bộ và cấu hình CVAT trong `.env` trước khi pipeline phát hành hàng chờ chính thức. Không tạo QC giả. Khi thiếu dependency hoặc artifact, pipeline dừng an toàn. Không commit `.env`, `data/`, `local/`, point cloud, ảnh, calibration hay artifact QC chứa dữ liệu VF.

## Kiểm thử và trạng thái handoff

- `pytest`: 79 passed; 10 kiểm thử hồi quy mới, dùng fixture tổng hợp không chứa dữ liệu cảm biến.
- `git diff --check`: chạy trước commit.
- Clone s?ch: c?i `requirements.txt`, c?i pytest cho test runner; ch?y to?n b? b? test ??t 79 passed.
- Workspace hiện không có sáu file `*_fixed.json`, `batch_report_sau_sua.json` hay QC reviewer được xác nhận; do đó **QC chính thức chưa sẵn sàng/chưa hoàn tất**. Không có dữ liệu QC được tạo cho handoff này.
- PR giữ Draft. Không chuyển trạng thái và không merge.

## Việc Lead cần xác nhận khi nhận artifact P2/P3

1. P2 cung cấp sáu file cuối, report sau sửa và package dữ liệu tương ứng; P3 cung cấp audit/fix logs thực tế.
2. Chạy pipeline trên đúng phiên bản; reviewer mở đúng task/job/frame/cuboid CVAT và xác nhận trực tiếp.
3. Đọc bằng chứng theo mã lỗi/mức trong `decision.md` và tự chốt verdict, nguyên nhân; QC không ghi thay quyết định của Lead.
4. Chỉ xem checkpoint nhóm hoàn tất khi validator chính thức báo thành công.
