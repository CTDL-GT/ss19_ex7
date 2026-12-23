from len_xe import boarding_order


def test_example():
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]
    original_app, original_counter = app.copy(), counter.copy()
    assert boarding_order(app, counter) == ["V512", "V108", "V430", "V220", "V601", "V305"]
    assert app == original_app and counter == original_counter


def test_empty_sources():
    assert boarding_order([], []) == []


def test_one_source_empty():
    tickets = [("07:00", "A"), ("08:00", "B")]
    assert boarding_order(tickets, []) == ["A", "B"]
    assert boarding_order([], tickets) == ["A", "B"]
    assert tickets == [("07:00", "A"), ("08:00", "B")]


def test_tie_uses_source_not_code():
    assert boarding_order([("07:05", "Z")], [("07:05", "A")]) == ["Z", "A"]


def test_counter_remaining():
    assert boarding_order([("07:00", "A")], [("08:00", "B"), ("09:00", "C")]) == ["A", "B", "C"]


def test_app_remaining():
    assert boarding_order([("08:00", "B"), ("09:00", "C")], [("07:00", "A")]) == ["A", "B", "C"]

