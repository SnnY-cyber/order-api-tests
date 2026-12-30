import sqlite3

import requests


def test_total_in_database():
    created = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 1, "quantity": 10},
    )
    order = created.json()

    db = sqlite3.connect("shop.db")
    row = db.execute("SELECT total FROM orders WHERE id = ?", (order["id"],)).fetchone()
    db.close()

    assert row[0] == order["total"]