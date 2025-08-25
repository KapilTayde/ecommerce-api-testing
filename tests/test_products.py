from utils.api_client import get, post, delete

def test_get_products():
    res = get("/products")
    assert res.status_code == 200
    assert len(res.json()) > 0

def test_single_product():
    res = get("/products/1")
    assert res.status_code == 200
    assert "id" in res.json()

def test_create_cart():
    data = {
        "userId": 1,
        "products": [{"productId": 1, "quantity": 2}]
    }
    res = post("/carts", data)
    assert res.status_code == 200 or res.status_code == 201

def test_delete_cart():
    res = delete("/carts/1")
    assert res.status_code in [200, 204]

