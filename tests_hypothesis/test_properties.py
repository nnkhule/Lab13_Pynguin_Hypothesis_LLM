"""Specification-based properties for calc.py."""

import pytest
from hypothesis import assume, example, given, strategies as st

import calc


@given(score=st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_letter_grade_is_in_documented_output_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=st.one_of(st.integers(min_value=-100, max_value=-1), st.integers(min_value=101, max_value=200)))
def test_letter_grade_rejects_scores_outside_specification(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=30))
def test_gpa_stays_within_grade_point_bounds(scores):
    assert 0 <= calc.gpa(scores) <= 4


def test_gpa_rejects_empty_score_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False), min_size=1, max_size=20))
def test_gpa_is_invariant_to_course_order(scores):
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


@given(gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False), credits=st.integers(min_value=0, max_value=60), violation=st.booleans())
def test_scholarship_is_one_of_documented_amounts(gpa_val, credits, violation):
    assert calc.scholarship(gpa_val, credits, violation) in {0, 50, 70, 100}


@given(gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False), credits=st.integers(min_value=0, max_value=60))
def test_violation_always_removes_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(gpa_val=st.one_of(st.floats(min_value=-100, max_value=-0.01, allow_nan=False, allow_infinity=False), st.floats(min_value=4.01, max_value=10, allow_nan=False, allow_infinity=False)), credits=st.integers(min_value=0, max_value=60))
def test_scholarship_rejects_gpa_outside_specification(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@given(gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False), credits=st.integers(min_value=-100, max_value=-1))
def test_scholarship_rejects_negative_credits(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@given(
    att=st.integers(0, 10), lab=st.integers(0, 40),
    quiz1=st.integers(0, 10), quiz2=st.integers(0, 10), exam=st.integers(0, 30),
)
def test_valid_total_score_stays_between_zero_and_one_hundred(att, lab, quiz1, quiz2, exam):
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= total <= 100


@given(
    att=st.integers(0, 10), lab=st.integers(0, 40),
    quiz1=st.integers(0, 10), quiz2=st.integers(0, 10), exam=st.integers(0, 30),
    field=st.sampled_from(("att", "lab", "quiz1", "quiz2", "exam")),
    increment=st.integers(min_value=0, max_value=4),
)
def test_total_score_is_monotonic_when_a_component_increases(att, lab, quiz1, quiz2, exam, field, increment):
    values = {"att": att, "lab": lab, "quiz1": quiz1, "quiz2": quiz2, "exam": exam}
    maximum = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}[field]
    assume(values[field] + increment <= maximum)
    before = calc.total_score(**values)
    values[field] += increment
    assert calc.total_score(**values) >= before


@pytest.mark.parametrize("field", ("att", "lab", "quiz1", "quiz2", "exam"))
@given(value=st.integers(min_value=-100, max_value=-1))
def test_total_score_rejects_each_field_below_its_minimum(field, value):
    values = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    values[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**values)


@pytest.mark.parametrize(
    "field,maximum",
    [("att", 10), ("quiz1", 10), ("quiz2", 10), ("exam", 30)],
)
@given(value=st.integers(min_value=11, max_value=1000))
def test_total_score_rejects_each_other_field_above_its_maximum(field, maximum, value):
    assume(value > maximum)
    values = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    values[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**values)


@given(lab=st.integers(min_value=41, max_value=100))
@example(lab=41)
@pytest.mark.xfail(strict=True, reason="calc.total_score accepts lab values above its documented maximum")
def test_total_score_rejects_lab_above_documented_maximum(lab):
    with pytest.raises(ValueError):
        calc.total_score(att=5, lab=lab, quiz1=5, quiz2=5, exam=15)
