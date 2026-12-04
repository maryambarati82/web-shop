from shop import in_stock


def test_in_stock():
    stock = {"A101": 5, "B202": 0}

    assert in_stock(stock, "A101") is True
    assert in_stock(stock, "B202") is False
    assert in_stock(stock, "C303") is False