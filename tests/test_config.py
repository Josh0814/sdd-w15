import config


def test_levels():
    assert config.LEVELS == ["基礎", "進階"]


def test_limits():
    assert config.CARD_COUNT == 3
    assert config.MAX_INPUT_CHARS == 1000