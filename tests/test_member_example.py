import service
from ai_client import make_fake_ask


def test_make_cards_success():
    result = service.make_cards("筆記", "基礎", make_fake_ask("Q: 問\nA: 答"))
    assert result["ok"]
    assert result["cards"] == [{"q": "問", "a": "答"}]


def test_blank_notes():
    result = service.make_cards("   ", "基礎", make_fake_ask(""))
    assert result["message"] == "請先貼上筆記內容。"


def test_bad_reply():
    result = service.make_cards("筆記", "基礎", make_fake_ask("沒有格式"))
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"