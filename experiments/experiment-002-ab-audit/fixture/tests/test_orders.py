from src.orders import total_price

def test_total():
    assert total_price([1, 2]) == 3
