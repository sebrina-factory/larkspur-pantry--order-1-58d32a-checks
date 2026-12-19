from app.rules import HELPERS


def _f():
    assert 'validate_meal_swap' in HELPERS, 'helper validate_meal_swap is not registered'
    return HELPERS['validate_meal_swap']['fn']


def test_validate_meal_swap_example_0():
    assert _f()(**{'target_meal_allergens': ['nuts'], 'subscription_allergens': ['nuts', 'dairy']}) == False

def test_validate_meal_swap_example_1():
    assert _f()(**{'target_meal_allergens': ['gluten'], 'subscription_allergens': ['nuts', 'dairy']}) == True

def test_validate_meal_swap_example_2():
    assert _f()(**{'target_meal_allergens': ['dairy', 'soy'], 'subscription_allergens': ['dairy']}) == False


# --- examiner's edge cases ---
def test_both_lists_empty():
    # No allergens declared anywhere – swap should be allowed
    assert _f()(target_meal_allergens=[], subscription_allergens=[])


def test_target_empty_subscription_nonempty():
    # No allergens in the target meal – always allowed
    assert _f()(target_meal_allergens=[], subscription_allergens=["nuts", "dairy"])


def test_subscription_empty_target_nonempty():
    # Subscription declares no allergens – any target is allowed
    assert _f()(target_meal_allergens=["gluten"], subscription_allergens=[])


def test_no_overlap_single_item():
    # Single allergen in each list but they differ – allowed
    assert _f()(target_meal_allergens=["gluten"], subscription_allergens=["nuts"])


def test_exact_one_overlap():
    # Single allergen appears in both lists – swap must be refused
    assert not _f()(target_meal_allergens=["nuts"], subscription_allergens=["nuts"])


def test_multiple_overlap():
    # More than one overlapping allergen – swap must be refused
    assert not _f()(target_meal_allergens=["dairy", "soy"], subscription_allergens=["dairy", "nuts"])


def test_no_overlap_multiple_items():
    # Multiple allergens in each list but none intersect – allowed
    assert _f()(target_meal_allergens=["gluten", "soy"], subscription_allergens=["nuts", "dairy"])


def test_duplicate_allergens_in_target():
    # Duplicated allergen in target that is also declared – still refused
    assert not _f()(target_meal_allergens=["nuts", "nuts"], subscription_allergens=["nuts", "dairy"])


def test_duplicate_allergens_in_subscription():
    # Duplicated allergen in subscription – still refused if present in target
    assert not _f()(target_meal_allergens=["dairy"], subscription_allergens=["dairy", "dairy"])


def test_case_sensitivity():
    # Different capitalisation should be treated as distinct strings (no overlap)
    assert _f()(target_meal_allergens=["Nuts"], subscription_allergens=["nuts"])
