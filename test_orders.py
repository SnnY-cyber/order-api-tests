import pytest
import requests

# xfail marks a test that we expect to fail because of a known bug.
# strict=True makes the run red if the test starts passing, so we know the bug is fixed.


# No key needed for the product list
def test_products():
    response = requests.get("http://localhost:8000/products")
    assert response.status_code == 200


# 2 Mouse x 300 = 600
def test_create_order():
    response = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 2, "quantity": 2},
    )
    assert response.status_code == 201
    assert response.json()["total"] == 600

@pytest.mark.xfail(reason="Bug 1: the API accepts -1 and returns 201", strict=True)
def test_negative_quantity():
    response = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 2, "quantity": -1},
    )
    assert response.status_code == 400

@pytest.mark.xfail(reason="Bug 2: the response says 450, but the order is saved as 500", strict=True)
def test_discount_is_saved():
    headers = {"X-Api-Key": "ayse-key"}
    created = requests.post(
        "http://localhost:8000/orders",
        headers=headers,
        json={"product_id": 1, "quantity": 10},
    )
    assert created.json()["total"] == 450

    # Read the same order again to see what was really saved
    order_id = created.json()["id"]
    saved = requests.get(f"http://localhost:8000/orders/{order_id}", headers=headers)
    assert saved.json()["total"] == 450

@pytest.mark.xfail(reason="Bug 3: Mehmet can open an order that belongs to Ayse", strict=True)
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
    # Either code is fine, as long as the order is not shown
    assert response.status_code in (403, 404)

@pytest.mark.xfail(reason="Bug 4: sending the same reference twice creates two orders", strict=True)
def test_same_reference_creates_one_order():
    url = "http://localhost:8000/orders"
    headers = {"X-Api-Key": "ayse-key"}
    order = {"product_id": 3, "quantity": 1, "reference": "test-1"}

    # Count after the first request, so older orders do not affect the result
    requests.post(url, headers=headers, json=order)
    count_before = len(requests.get(url, headers=headers).json())

    requests.post(url, headers=headers, json=order)
    count_after = len(requests.get(url, headers=headers).json())

    assert count_after == count_before
