from pricing_module import calculate_price

def test_base_surge():
    assert calculate_price(10, 10) == 23

def test_price_lower_bound():
    assert calculate_price(0, 5) == 8
    assert calculate_price(0, 11) == 8.3

def test_surge():
    assert calculate_price(0, 0, 3) == 24
    assert calculate_price(1, 1, 2) == 16
    assert calculate_price(10, 10, 2) == 45.9
    assert calculate_price(1, 1, 1.999999999) == 16
    assert calculate_price(10, 10, 1.999999999) == 45.9
