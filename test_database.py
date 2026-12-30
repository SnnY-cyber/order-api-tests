import sqlite3

import pytest
import requests


# Bug 2 again, this time checked in the database with SQL
@pytest.mark.xfail(reason="Bug 2: the database has 500 instead of 450", strict=True)
def test_total_in_database():
    created = requests.post(
        "http://localhost:8000/orders",
        headers={"X-Api-Key": "ayse-key"},
        json={"product_id": 1, "quantity": 10},
    )
    order = created.json()

    # shop.db is the file the API saves to, so run pytest from this folder
    db = sqlite3.connect("shop.db")
    row = db.execute("SELECT total FROM orders WHERE id = ?", (order["id"],)).fetchone()
    db.close()

    # row[0] is the total column
    assert row[0] == order["total"]
