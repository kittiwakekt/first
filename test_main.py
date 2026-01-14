from main import is_even, get_avg, add

def test_is_even():
    assert is_even(5) == False
    assert is_even(52) == True
    assert is_even(0) == True

def test_get_avg():
    assert get_avg([1, 3]) == 2
    assert get_avg([1, 3, 8]) == 4
    assert get_avg([-1, 3]) == 1
    assert get_avg([0, 0]) == 0
    assert get_avg([7]) == 7
    assert get_avg([0]) == 0
    assert get_avg([-7, -2]) == -4.5

def test_get_avg_empty():
    assert get_avg([]) == 0

def test_get_avg_float():
    assert get_avg([1.5, 2.5, 3.5]) == 2.5

def test_add():
    assert add(2, 8) == 10
    assert add(-8, -4) == -12
    assert add(5, -4) == 1