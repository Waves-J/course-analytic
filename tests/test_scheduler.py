import pytest
from courseanalytic.scheduler import State, process_review

def test_first_review_pass():
    s = State(2.5, 0, 0)

    s = process_review(s, 4)
    assert s.ef == 2.5
    assert s.repetitions == 1
    assert s.interval == 1

    s = process_review(s, 4)
    assert s.ef == 2.5
    assert s.repetitions == 2
    assert s.interval == 6

    s = process_review(s, 4)
    assert s.ef == 2.5
    assert s.repetitions == 3
    assert s.interval == 15

    s = process_review(s, 3)
    assert s.ef == pytest.approx(2.36)
    assert s.repetitions == 4
    assert s.interval == 36

def test_fail_review():
    s = State(2.3, 0, 0)

    s = process_review(s, 4)
    assert s.ef == 2.3
    assert s.repetitions == 1
    assert s.interval == 1

    s = process_review(s, 4)
    assert s.ef == 2.3
    assert s.repetitions == 2
    assert s.interval == 6

    s = process_review(s, 2)
    assert s.ef == 2.3
    assert s.repetitions == 0
    assert s.interval == 1

def test_lower_bound():
    s = State(1.35, 0, 0)

    s = process_review(s, 3)
    assert s.ef == 1.3
    assert s.repetitions == 1
    assert s.interval == 1

    s = process_review(s, 3)
    assert s.ef == 1.3
    assert s.repetitions == 2
    assert s.interval == 6

def test_invalid_range():
    with pytest.raises(ValueError):
        s = State(2.3, 1, 1)
        s = process_review(s, -1)
    with pytest.raises(ValueError):
        s = State(2.3, 1, 1)
        s = process_review(s, 6)
    
