"""Content checks for the pilot kit under pilot/ (issue #4)."""

import re
from pathlib import Path

PILOT = Path(__file__).resolve().parent.parent / "pilot"
DESIGN = PILOT.parent / "docs" / "founder-vn-design.md"

# Pre-registered on 30/11/2026 (design Q61): the sender copies these lines verbatim, so a change
# to any word is a change to the pilot's measurement and must show up as a red test.
FROZEN_QUESTIONS = (
    "1. Từ buổi gặp thứ hai đến nay, anh/chị đã làm gì cụ thể cho dự định kinh doanh này (nếu có)?",
    "2. Hiện anh/chị dự định giá bán, địa điểm, vốn và việc mở hay không mở như thế nào? "
    "Xin anh/chị nêu lại cả bốn mục.",
    "3. Kế hoạch mà anh/chị nhận có ảnh hưởng đến các dự định đó không? "
    "Nếu có, xin anh/chị nói rõ phần nào.",
)


def read(name: str) -> str:
    return (PILOT / name).read_text(encoding="utf-8")


def test_consent_names_api_publication_deletion_withdrawal_and_law() -> None:
    text = read("consent.md")
    for needle in ("91/2025/QH15", "API", "bên thứ ba", "ẩn danh", "90 ngày", "rút lại"):
        assert needle in text, needle
    assert "đồng ý giữ" in text
    assert "[LIÊN HỆ RÚT LẠI" in text


def test_baseline_has_four_fields_date_and_acknowledgement() -> None:
    text = read("baseline.md")
    for needle in ("Giá dự định", "Địa điểm", "Vốn", "Mở hay không mở", "Ngày ghi", "xác nhận"):
        assert needle in text, needle


def test_follow_up_questions_are_three_preregistered_and_sent_by_someone_else() -> None:
    text = read("follow-up-questions.md")
    assert "một trong bốn mục baseline khác đi so với văn bản intake" in text
    assert len(re.findall(r"^[123]\. ", text, re.M)) == 3
    assert "+14 ngày" in text
    assert "không phải Người hỗ trợ" in text


def test_follow_up_questions_are_frozen_verbatim_on_30_11_2026() -> None:
    text = read("follow-up-questions.md")
    assert "Chốt nguyên văn ngày 30/11/2026" in text
    lines = text.splitlines()
    for question in FROZEN_QUESTIONS:
        assert question in lines, question
    assert "\n- Q61 (2026-11-30" in DESIGN.read_text(encoding="utf-8")


def test_results_template_has_columns_and_descriptive_caveat() -> None:
    text = read("results-template.md")
    for col in (
        "Mã người tham gia",
        "Ngành",
        "Giá",
        "Địa điểm",
        "Vốn",
        "Mở/không mở",
        "Câu 1",
        "Câu 2",
        "Câu 3",
        "Đổi quyết định",
        "Ghi chú",
    ):
        assert col in text, col
    assert "n = 20" in text
    assert "mô tả" in text


def test_runbook_covers_two_sessions_offline_run_pdf_root_and_deletion() -> None:
    text = read("runbook.md")
    for needle in (
        "30 phút",
        "45–60 phút",
        "đợt A",
        "ngoại tuyến",
        "PDF",
        "Zalo",
        "ngoài git",
        "90 ngày",
        "xóa",
    ):
        assert needle in text, needle


def test_pilot_kit_has_no_dollar_and_no_phone_numbers() -> None:
    paths = sorted(PILOT.glob("*.md"))
    assert len(paths) == 6
    for path in paths:
        text = path.read_text(encoding="utf-8")
        assert "$" not in text, path.name
        assert not re.search(r"\b0\d{9}\b", text), path.name


def test_runbook_carries_pdf_export_recipe() -> None:
    text = read("runbook.md")
    assert "### Xuất PDF" in text
    for needle in (
        "uvx --from markdown python -m markdown",
        "--print-to-pdf",
        'charset="utf-8"',
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "google-chrome",
        "chromium",
        "founder/business-plan.pdf",
        "chỉ cần mạng",
        "không gửi kế hoạch đi đâu",
    ):
        assert needle in text, needle
    after = text.split("### Xuất PDF", 1)[1]
    assert "Zalo" in after
    assert "xóa cùng thư mục dự án" in after


def test_permits_example_addendum_is_optional_fnb_only_with_approval_withdrawal_and_retention() -> (
    None
):
    # Design Q62: (a) separate and optional, F&B Owners only; (b) only permits.md, anonymised;
    # (c) the Owner approves the final file; (d) withdrawal and what cannot be recalled;
    # (e) the signed addendum outlives the 90-day consent form only when the Owner agreed.
    text = read("consent-permits-example.md")
    for needle in (
        "ngành ăn uống",
        "vẫn tham gia pilot",
        "`permits.md`",
        "`examples/`",
        "Không file nào khác",
        "tên cơ sở",
        "cấp quận, huyện cũ",
        "con số nào từ phần tài chính",
        "bản ẩn danh cuối cùng",
        "gỡ khỏi bản hiện hành của repo",
        "lịch sử git",
        "không thu hồi được",
        "`consent.md` mục 6",
        "giữ đến khi file bị gỡ",
        "hủy cùng `consent.md`",
        "Mã người tham gia",
    ):
        assert needle in text, needle
    boxes = [line for line in text.splitlines() if line.startswith("- [ ] ")]
    assert len(boxes) == 2
    assert boxes[0].startswith("- [ ] Tôi đồng ý") and boxes[1].startswith("- [ ] Tôi không đồng ý")


def test_consent_runbook_and_design_point_to_the_permits_example_addendum() -> None:
    publication = read("consent.md").split("## 3.", 1)[1].split("\n## 4.", 1)[0]
    assert "`consent-permits-example.md`" in publication and "ăn uống" in publication
    runbook = read("runbook.md")
    assert "`consent-permits-example.md`" in runbook.split("## Trước buổi gặp thứ nhất", 1)[0]
    session_1 = runbook.split("## Buổi 1", 1)[1].split("\n## ", 1)[0]
    assert "`consent-permits-example.md`" in session_1 and "ăn uống" in session_1
    deletion = runbook.split("## Sau 90 ngày: xóa", 1)[1].split("\n## ", 1)[0]
    assert "`consent-permits-example.md`" in deletion and "gỡ" in deletion
    publishing = runbook.split("## Công bố", 1)[1]
    assert "`examples/`" in publishing and "Q62" in publishing
    design = DESIGN.read_text(encoding="utf-8")
    assert "\n- Q62 (2026-11-30" in design
    pilot_section = design.split("## 6. Pilot", 1)[1].split("\n## 7.", 1)[0]
    assert "`pilot/consent-permits-example.md`" in pilot_section and "(Q62)" in pilot_section
