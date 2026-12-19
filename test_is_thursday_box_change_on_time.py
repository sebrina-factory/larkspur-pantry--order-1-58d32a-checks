from app.rules import HELPERS


def _f():
    assert 'is_thursday_box_change_on_time' in HELPERS, 'helper is_thursday_box_change_on_time is not registered'
    return HELPERS['is_thursday_box_change_on_time']['fn']


def test_is_thursday_box_change_on_time_example_0():
    assert _f()(**{'request_day': 'Tuesday', 'request_hour': 17}) == True

def test_is_thursday_box_change_on_time_example_1():
    assert _f()(**{'request_day': 'Tuesday', 'request_hour': 18}) == False

def test_is_thursday_box_change_on_time_example_2():
    assert _f()(**{'request_day': 'Monday', 'request_hour': 12}) == True

def test_is_thursday_box_change_on_time_example_3():
    assert _f()(**{'request_day': 'Wednesday', 'request_hour': 9}) == False


# --- examiner's edge cases ---
def test_thursday_box_before_limit_monday_any_hour():
    assert _f()(request_day="Monday", request_hour=12) is True


def test_thursday_box_before_limit_tuesday_one_hour_before_cutoff():
    assert _f()(request_day="Tuesday", request_hour=17) is True


def test_thursday_box_at_exact_cutoff_tuesday_18():
    assert _f()(request_day="Tuesday", request_hour=18) is False


def test_thursday_box_one_hour_after_cutoff_tuesday_19():
    assert _f()(request_day="Tuesday", request_hour=19) is False


def test_thursday_box_day_after_cutoff_wednesday_any_hour():
    assert _f()(request_day="Wednesday", request_hour=9) is False


def test_thursday_box_zero_hour_tuesday():
    assert _f()(request_day="Tuesday", request_hour=0) is True


def test_thursday_box_zero_hour_monday():
    assert _f()(request_day="Monday", request_hour=0) is True


def test_thursday_box_late_hour_tuesday_23():
    assert _f()(request_day="Tuesday", request_hour=23) is False
