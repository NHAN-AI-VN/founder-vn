# Evidence: issue #20, chuẩn bị pilot: chốt ba câu hỏi theo dõi (Q61) và phụ lục đồng thuận công bố `permits.md` (Q62)

Thay đổi của operator, không có lane. Hai quyết định ra từ một vòng grill trong phiên Kiro CLI ngày 30/11/2026 (operator trả lời "đồng ý" cho cả hai đề xuất) và lên `main` qua một PR có nhãn `harness:auto-merge`. #20 (T19) là ticket `ready-for-human`; phần này chỉ chuẩn bị cho nó và không chứng minh tiêu chí chấp nhận nào của T19.

## Seam

Suy từ hai quyết định (không có ticket riêng, nên không có mục Seam của ticket):

- `pilot/follow-up-questions.md`: văn bản người gửi chép nguyên văn ở +14 ngày. Ghim bằng `tests/test_pilot_kit.py::test_follow_up_questions_are_frozen_verbatim_on_30_11_2026` (dòng ngày chốt, ba câu nguyên văn, mục Q61).
- `pilot/consent-permits-example.md`, `pilot/consent.md` mục 3, `pilot/runbook.md` (bộ tài liệu, Buổi 1, xóa sau 90 ngày, công bố) và §6 của `docs/founder-vn-design.md`: văn bản Người hỗ trợ đọc với Chủ hộ. Ghim bằng `test_permits_example_addendum_is_optional_fnb_only_with_approval_withdrawal_and_retention` và `test_consent_runbook_and_design_point_to_the_permits_example_addendum`.
- Dải `Q1–Q62` ở đề mục nhật ký quyết định và trong `AGENTS.md`: ghim bằng hai test có sẵn, `tests/test_front_door.py::test_design_and_standards_record_q60` và `tests/test_install.py::test_design_and_standards_record_q57`, theo tiền lệ của #144 và #148.

Không đổi `src/`, `skills/`, `examples/`.

## Lát

| Lát | Test | Assertion lúc đỏ | Xanh |
|---|---|---|---|
| Chốt câu hỏi (Q61), commit `8d2c210` | `test_follow_up_questions_are_frozen_verbatim_on_30_11_2026` | `assert 'Chốt nguyên văn ngày 30/11/2026' in '# Ba câu hỏi đăng ký trước (gửi sau 14 ngày)…'` (1 failed, 7 passed) | `uv run pytest tests/test_pilot_kit.py tests/test_front_door.py tests/test_install.py -q`: 54 passed |
| Phụ lục (Q62), commit `0ffc576` | hai test mới, cùng `test_pilot_kit_has_no_dollar_and_no_phone_numbers` (số file trong `pilot/` từ 5 thành 6) | `assert 5 == 6`; `FileNotFoundError: … pilot/consent-permits-example.md`; mục 3 của `consent.md` chưa trỏ tới phụ lục; `'(Q1–Q62)'` chưa có trong bản thiết kế (5 failed, 51 passed) | cùng lệnh: 56 passed |

Witness trên bản sửa tạm, không commit, rồi khôi phục:

- Bỏ chữ "cụ thể" khỏi câu 1 của `pilot/follow-up-questions.md`: `test_follow_up_questions_are_frozen_verbatim_on_30_11_2026` đỏ trên đúng dòng câu 1 (`AssertionError: 1. Từ buổi gặp thứ hai đến nay, …`). Khôi phục: `tests/test_pilot_kit.py` 8 passed.
- Đổi "dự án không thu hồi được" thành "dự án sẽ cố gắng xử lý" trong phụ lục: test phụ lục đỏ (`AssertionError: không thu hồi được`). Khôi phục: 10 passed.

`bash scripts/harness/check-doc-paths.sh`: `23 path(s) in 2 file(s) exist`.

## Cổng ba đoạn

HEAD của cổng: 0ffc576bf1b08c2dd2ce1dab15ce76e6fe3d6ef6 (commit mã cuối; sau đó chỉ thêm commit bằng chứng này). Mỗi đoạn chạy một lần; số liệu đọc từ `.harness/gate-*.log`.

```text
All checks passed!                        (static)
skill-lint: 10 skills checked, 19 example file(s), 0 finding(s) (package version 0.3.1)   (static)
505 passed in 22.88s                      (unit)
Successfully built dist/founder_vn-0.3.1-py3-none-any.whl   (build)
gate-segment verify: GREEN on 0ffc576bf1b08c2dd2ce1dab15ce76e6fe3d6ef6
```

## Giới hạn

- Test chỉ kiểm chuỗi trong văn bản. Chúng không chứng minh phụ lục đúng luật, dễ hiểu với Chủ hộ, hay dùng được trong một buổi gặp thật; chưa chạy với Chủ hộ thật nào.
- Chưa có luật sư xem `consent.md` lẫn phụ lục. Mục giới hạn của `docs/evidence/issue-4-pilot-kit.md` khuyên làm việc đó trước khi dùng; nay nên xem cả hai phiếu trong một lần.
- Kênh liên hệ rút lại vẫn là chỗ trống `[LIÊN HỆ RÚT LẠI: …]`, đúng như test của #4 đòi. Chủ dự án ghi nó vào bản in trước buổi 1 (runbook, "Trước buổi gặp thứ nhất", bước 3).
- Ghim nguyên văn ba câu không ngăn một lần sửa có chủ ý kèm sửa test; nó làm lần sửa ấy lộ ra trong diff.
- Hai chi tiết không có trong gói operator đã duyệt, được chốt theo hướng thận trọng nhất và ghi trong Q62: lời duyệt bản cuối đi qua Zalo và ảnh chụp lời duyệt được giữ cùng phụ lục; tới ngày thứ 90 kể từ buổi 2 mà file chưa công bố thì sự đồng ý hết hiệu lực và phụ lục hủy cùng `consent.md`. Hệ quả cho #113: bản ẩn danh phải công bố trong 90 ngày kể từ buổi 2 của Chủ hộ ấy, và khi Chủ hộ chọn xóa thư mục ở ngày 90 thì `founder-permits` phải chạy trên thư mục ấy trước ngày đó.
- User story 48 của spec #1 và §5 (một case mẫu) chưa đổi; lane T20c sửa khi có ví dụ thật, như #113 ghi.
