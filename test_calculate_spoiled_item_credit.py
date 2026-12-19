from app.rules import HELPERS


def _f():
    assert 'calculate_spoiled_item_credit' in HELPERS, 'helper calculate_spoiled_item_credit is not registered'
    return HELPERS['calculate_spoiled_item_credit']['fn']


def test_calculate_spoiled_item_credit_example_0():
    assert _f()(**{'meal_price_cents': 1250, 'has_photo': True}) == 1250

def test_calculate_spoiled_item_credit_example_1():
    assert _f()(**{'meal_price_cents': 1250, 'has_photo': False}) == 0

def test_calculate_spoiled_item_credit_example_2():
    assert _f()(**{'meal_price_cents': 1400, 'has_photo': True}) == 1400

def test_calculate_spoiled_item_credit_example_3():
    assert _f()(**{'meal_price_cents': 1400, 'has_photo': False}) == 0


# --- examiner's edge cases ---
def test_spoiled_item_credit_with_photo_positive():
    assert _f()(meal_price_cents=1250, has_photo=True) == 1250


def test_spoiled_item_credit_without_photo_positive():
    assert _f()(meal_price_cents=1250, has_photo=False) == 0


def test_spoiled_item_credit_with_photo_zero_price():
    assert _f()(meal_price_cents=0, has_photo=True) == 0


def test_spoiled_item_credit_without_photo_zero_price():
    assert _f()(meal_price_cents=0, has_photo=False) == 0


def test_spoiled_item_credit_with_photo_negative_price():
    # Edge case: price below zero – function should return the exact value when a photo is provided
    assert _f()(meal_price_cents=-100, has_photo=True) == -100


def test_spoiled_item_credit_without_photo_negative_price():
    # Even with a negative price, no photo means zero credit
    assert _f()(meal_price_cents=-100, has_photo=False) == 0


def test_spoiled_item_credit_with_photo_max_int():
    # Boundary test with a very large price (near 32‑bit signed int max)
    max_int = 2_147_483_647
    assert _f()(meal_price_cents=max_int, has_photo=True) == max_int


def test_spoiled_item_credit_without_photo_max_int():
    max_int = 2_147_483_647
    assert _f()(meal_price_cents=max_int, has_photo=False) == 0
