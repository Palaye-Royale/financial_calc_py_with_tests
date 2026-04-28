import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax
)

def test_simple_interest_basic():
    assert calculate_simple_interest(1000, 5, 3) == 150.0
    assert calculate_simple_interest(500, 10, 2) == 100.0


def test_simple_interest_zero_values():
    assert calculate_simple_interest(0, 5, 3) == 0.0
    assert calculate_simple_interest(1000, 0, 3) == 0.0
    assert calculate_simple_interest(1000, 5, 0) == 0.0

def test_simple_interest_negative_values():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 5, 3)
    
    with pytest.raises(ValueError):
        calculate_simple_interest(100, -5, 3)
    
    with pytest.raises(ValueError):
        calculate_simple_interest(100, 5, -3)

def test_compound_interest_basic():
    assert round(calculate_compound_interest(1000, 5, 3), 3) == 1157.625
    assert round(calculate_compound_interest(1000, 5, 3, 12), 2) == 1161.47

def test_compound_interest_zero_values():
    assert calculate_compound_interest(0, 5, 3) == 0.0
    assert calculate_compound_interest(1000, 0, 3) == 1000.0
    assert calculate_compound_interest(1000, 5, 0) == 1000.0

def test_compound_interest_negative_values():
    with pytest.raises(ValueError):
        calculate_compound_interest(-100, 5, 3)
    
    with pytest.raises(ValueError):
        calculate_compound_interest(100, -5, 3)
    
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 5, -3)

def test_compound_interest_invalid_n():
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 3, 0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 3, -1)

def test_tax_basic():
    assert calculate_tax(10000, 13) == 1300.0
    assert calculate_tax(5000, 20) == 1000.0

def test_tax_zero_values():
    assert calculate_tax(0, 13) == 0.0
    assert calculate_tax(10000, 0) == 0.0

def test_tax_invalid_tax_rate():
    with pytest.raises(ValueError):
        calculate_tax(10000, -5)
    
    with pytest.raises(ValueError):
        calculate_tax(10000, 105)
    
def test_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-1000, 13)
