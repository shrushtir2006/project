from product_stock import stock_status

def test_in_stock():
    quantity = 50
    assert stock_status(quantity) == "In Stock"

def test_limited_stock():
    quantity = 10
    assert stock_status(quantity) == "Limited Stock"

def test_out_of_stock_zero():
    quantity = 0
    assert stock_status(quantity) == "Out of Stock"

def test_out_of_stock_negative():
    quantity = -5
    assert stock_status(quantity) == "Out of Stock"