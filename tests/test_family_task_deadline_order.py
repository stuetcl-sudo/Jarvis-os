from app.family_tasks import _due_sort_value


def test_offset_deadlines_sort_by_the_same_clock():
    tasks = [
        {"summary": "Later", "due": "2026-07-03T07:00:00Z"},
        {"summary": "Earlier", "due": "2026-07-03T08:30:00+02:00"},
    ]
    assert [task["summary"] for task in sorted(tasks, key=_due_sort_value)] == ["Earlier", "Later"]


def test_equal_instants_keep_the_existing_summary_tiebreaker():
    tasks = [
        {"summary": "Zulu", "due": "2026-07-03T06:30:00Z"},
        {"summary": "alpha", "due": "2026-07-03T08:30:00+02:00"},
    ]
    assert [task["summary"] for task in sorted(tasks, key=_due_sort_value)] == ["alpha", "Zulu"]


def test_deadlines_without_offsets_keep_the_existing_sort_keys():
    for due, expected in [
        ("2026-07-03", (0, "2026-07-03T00:00:00", "task")),
        ("2026-07-03T07:00:00", (0, "2026-07-03T07:00:00", "task")),
        ("not-a-date", (0, "not-a-date", "task")),
        (None, (1, "", "task")),
    ]:
        assert _due_sort_value({"summary": "Task", "due": due}) == expected


def test_offset_can_move_deadline_before_the_local_date_boundary():
    tasks = [
        {"summary": "Date only", "due": "2026-07-03"},
        {"summary": "Already due", "due": "2026-07-03T01:00:00+02:00"},
    ]
    assert [task["summary"] for task in sorted(tasks, key=_due_sort_value)] == ["Already due", "Date only"]


def test_unrepresentable_utc_instant_retains_its_sort_key():
    due = "0001-01-01T00:00:00+01:00"
    assert _due_sort_value({"summary": "Task", "due": due}) == (0, due, "task")
