from app.rules import HELPERS


def _f():
    assert 'is_saturday_box_change_on_time' in HELPERS, 'helper is_saturday_box_change_on_time is not registered'
    return HELPERS['is_saturday_box_change_on_time']['fn']


def test_is_saturday_box_change_on_time_example_0():
    assert _f()(**{'request_day': 'Thursday', 'request_hour': 17}) == True

def test_is_saturday_box_change_on_time_example_1():
    assert _f()(**{'request_day': 'Thursday', 'request_hour': 18}) == False

def test_is_saturday_box_change_on_time_example_2():
    assert _f()(**{'request_day': 'Wednesday', 'request_hour': 15}) == True

def test_is_saturday_box_change_on_time_example_3():
    assert _f()(**{'request_day': 'Friday', 'request_hour': 10}) == False


# --- examiner's edge cases ---
def test_before_cutoff_true():
    assert _f()(request_day="Thursday", request_hour=17) is True


def test_at_cutoff_false():
    assert _f()(request_day="Thursday", request_hour=18) is False


def test_day_before_cutoff_true():
    # Wednesday any hour should be before the Thursday 18:00 cutoff
    assert _f()(request_day="Wednesday", request_hour=23) is True


def test_day_after_cutoff_false():
    # Friday is after the Thursday cutoff regardless of hour
    assert _f()(request_day="Friday", request_hour=0) is False
    assert _f()(request_day="Friday", request_hour=23) is False


def test_zero_hour_on_thursday_true():
    # Midnight on Thursday is well before 18:00
    assert _f()(request_day="Thursday", request_hour=0) is True


def test_edge_before_limit_true():
    # The last hour that should still be accepted is 17 on Thursday
    assert _f()(request_day="Thursday", request_hour=17) is True


def test_edge_after_limit_false():
    # The first hour that should be rejected is 18 on Thursday
    assert _f()(request_day="Thursday", request_hour=18) is False


def test_non_standard_day_false():
    # Any day that is not Monday‑Thursday should be rejected
    for day in ("Saturday", "Sunday", "Monday", "Tuesday"):
        assert _f()(request_day=day, request_hour=12) is False
