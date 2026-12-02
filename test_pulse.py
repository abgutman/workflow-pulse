from datetime import datetime
from zoneinfo import ZoneInfo
import pulse
ET = ZoneInfo("America/New_York")
def at(h, m): return datetime(2026, 12, 3, h, m, tzinfo=ET)
def test_fractional_window_excludes_before_quarter_past():
    assert not pulse.in_window(at(4, 0), 4.25, 5)
    assert not pulse.in_window(at(4, 14), 4.25, 5)
    assert pulse.in_window(at(4, 15), 4.25, 5)
    assert pulse.in_window(at(4, 59), 4.25, 5)
    assert not pulse.in_window(at(5, 0), 4.25, 5)
def test_integer_windows_unchanged():
    assert pulse.in_window(at(7, 0), 7, 21)
    assert pulse.in_window(at(20, 59), 7, 21)
    assert not pulse.in_window(at(21, 0), 7, 21)
    assert not pulse.in_window(at(6, 59), 7, 21)
def test_targets_inky_window():
    import json
    t=[x for x in json.load(open("targets.json")) if x["repo"].endswith("inky-court-digest")][0]
    assert t["active_hours_et"] == [4.25, 5]
