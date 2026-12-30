import requests 

def test_products():
    response = requests.get("http://localhost:8000/products")
    assert response.status_code == 200


def test_create_order():
    response = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 2, "quantity": 2},
    )
    assert response.status_code == 201
    assert response.json()["total"] == 600

def test_negative_quantity():
    response = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 2, "quantity": -1},
    )
    assert response.status_code == 400

def test_discount_is_saved():
    headers = {"X-Api-Key": "ayse-key"}
    created = requests.post(
        "http://localhost:8000/orders",
        headers=headers,
        json={"product_id": 1, "quantity": 10},
    )
    assert created.json()["total"] == 450

    order_id = created.json()["id"]
    saved = requests.get(f"http://localhost:8000/orders/{order_id}", headers=headers)
    assert saved.json()["total"] == 450

def test_user_cannot_see_others_order():
    created = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 2, "quantity": 1},
    )
    order_id = created.json()["id"]

    response = requests.get(
        f"http://localhost:8000/orders/{order_id}",
        headers={"X-Api-Key": "mehmet-key"},
    )
    assert response.status_code in (403, 404)

def test_same_reference_creates_one_order():
    url = "http://localhost:8000/orders"
    headers = {"X-Api-Key": "ayse-key"}
    order = {"product_id": 3, "quantity": 1, "reference": "test-1"}

    requests.post(url, headers=headers, json=order)
    count_before = len(requests.get(url, headers=headers).json())

    requests.post(url, headers=headers, json=order)
    count_after = len(requests.get(url, headers=headers).json())

    assert count_after == count_before