from app.rules import HELPERS


def _f():
    assert 'is_tuesday_box_change_on_time' in HELPERS, 'helper is_tuesday_box_change_on_time is not registered'
    return HELPERS['is_tuesday_box_change_on_time']['fn']


def test_is_tuesday_box_change_on_time_example_0():
    assert _f()(**{'request_day': 'Sunday', 'request_hour': 17}) == True

def test_is_tuesday_box_change_on_time_example_1():
    assert _f()(**{'request_day': 'Sunday', 'request_hour': 18}) == False

def test_is_tuesday_box_change_on_time_example_2():
    assert _f()(**{'request_day': 'Saturday', 'request_hour': 22}) == True

def test_is_tuesday_box_change_on_time_example_3():
    assert _f()(**{'request_day': 'Monday', 'request_hour': 10}) == False


# --- examiner's edge cases ---
def test_before_limit_sunday_17():
    assert _f()(request_day="Sunday", request_hour=17) is True


def test_on_limit_sunday_18():
    assert _f()(request_day="Sunday", request_hour=18) is False


def test_after_limit_sunday_19():
    assert _f()(request_day="Sunday", request_hour=19) is False


def test_day_before_limit_saturday_23():
    assert _f()(request_day="Saturday", request_hour=23) is True


def test_day_after_limit_monday_10():
    assert _f()(request_day="Monday", request_hour=10) is False


def test_zero_hour_sunday():
    assert _f()(request_day="Sunday", request_hour=0) is True


def test_zero_hour_monday():
    assert _f()(request_day="Monday", request_hour=0) is False


def test_last_hour_before_cutoff_sunday_17():
    # Same as before‑limit but explicitly testing the highest hour that is still allowed
    assert _f()(request_day="Sunday", request_hour=17) is True


def test_first_hour_after_cutoff_sunday_18():
    # Same as on‑limit but explicitly testing the first hour that is disallowed
    assert _f()(request_day="Sunday", request_hour=18) is False
