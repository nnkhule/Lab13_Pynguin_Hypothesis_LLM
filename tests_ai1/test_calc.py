"""Example-based pytest suite drafted by Codex from calc.py's specification."""

import pytest

import calc


@pytest.mark.parametrize(
    "score,expected",
    [(0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"), (70, "C"),
     (79.99, "C"), (80, "B"), (89.99, "B"), (90, "A"), (100, "A")],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_scores_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_averages_letter_grade_points():
    assert calc.gpa([95, 85, 75, 65, 55]) == pytest.approx(2)


def test_gpa_rejects_empty_input():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "gpa_val,credits,violation,expected",
    [(3.8, 15, False, 100), (3.4, 12, False, 70),
     (3.0, 0, False, 50), (2.99, 30, False, 0),
     (4.0, 30, True, 0)],
)
def test_scholarship_thresholds(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val,credits", [(-0.01, 10), (4.01, 10), (3.5, -1)])
def test_scholarship_rejects_invalid_numeric_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val,credits,expected",
    [(3.8, 14, 70), (3.4, 11, 50), (3.0, 0, 50)],
)
def test_scholarship_credit_threshold_edges(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_total_score_adds_valid_components():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "field,value",
    [("att", -1), ("att", 11), ("lab", -1), ("quiz1", -1),
     ("quiz1", 11), ("quiz2", -1), ("quiz2", 11), ("exam", -1), ("exam", 31)],
)
def test_total_score_rejects_out_of_range_component(field, value):
    values = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    values[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**values)


@pytest.mark.xfail(strict=True, reason="Implementation accepts lab=41 although the documented maximum is 40")
def test_total_score_rejects_lab_above_documented_maximum():
    with pytest.raises(ValueError):
        calc.total_score(5, 41, 5, 5, 15)


@pytest.mark.xfail(strict=True, reason="Implementation returns 101 although total_score must stay within 0..100")
def test_total_score_never_exceeds_one_hundred():
    assert calc.total_score(10, 41, 10, 10, 30) <= 100
