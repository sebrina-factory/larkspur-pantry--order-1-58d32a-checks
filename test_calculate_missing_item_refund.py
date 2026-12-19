from app.rules import HELPERS


def _f():
    assert 'calculate_missing_item_refund' in HELPERS, 'helper calculate_missing_item_refund is not registered'
    return HELPERS['calculate_missing_item_refund']['fn']


def test_calculate_missing_item_refund_example_0():
    assert _f()(**{'meal_price_cents': 1250}) == 1250

def test_calculate_missing_item_refund_example_1():
    assert _f()(**{'meal_price_cents': 999}) == 999

def test_calculate_missing_item_refund_example_2():
    assert _f()(**{'meal_price_cents': 1500}) == 1500


# --- examiner's edge cases ---
def test_refund_exact_example():
    assert _f()(meal_price_cents=1250) == 1250
    assert _f()(meal_price_cents=999) == 999
    assert _f()(meal_price_cents=1500) == 1500


def test_refund_zero_price():
    # Edge case: zero cents should be refunded as zero
    assert _f()(meal_price_cents=0) == 0


def test_refund_minimum_positive():
    # Edge case: the smallest positive price (1 cent)
    assert _f()(meal_price_cents=1) == 1


def test_refund_just_above_minimum():
    # Edge case: just above the minimum (2 cents)
    assert _f()(meal_price_cents=2) == 2


def test_refund_large_price():
    # Edge case: a very large price (near 32‑bit int limit)
    large_price = 2_147_483_647  # max 32‑bit signed int
    assert _f()(meal_price_cents=large_price) == large_price


def test_refund_negative_price():
    # Although not expected in normal operation, ensure the function
    # returns the input unchanged for a negative value.
    assert _f()(meal_price_cents=-100) == -100
