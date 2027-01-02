from analytics.number_check import unknown_numbers

FACTS = {
    "total_profit": 108.66,
    "drivers": [
        {"symbol": "0700.HK", "profit": 128.66},
        {"symbol": "AAPL", "profit": -20.00},
    ],
}


def test_correct_text():
    text = "The portfolio earned +108.66 EUR. 0700.HK led with +128.66 EUR, while AAPL lost -20.00 EUR."
    assert unknown_numbers(text, FACTS) == []


def test_invented_number():
    text = "The portfolio earned +108.66 EUR, or +1.5 percent."
    assert unknown_numbers(text, FACTS) == ["+1.5"]


def test_wrong_sign():
    text = "AAPL earned +20.00 EUR."
    assert unknown_numbers(text, FACTS) == ["+20.00"]