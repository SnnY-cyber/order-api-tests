# Order API tests

I'm testing a small order API, first by hand, then with pytest and SQL. The API was made for practice and has bugs in it on purpose. The ones I found by hand are in [notes.md](notes.md). Each of them now has a pytest test, and an SQL check compares the total in the API response with the one saved in the database. GitHub Actions runs all the tests on every push.

## Start the API

Requires Python 3.12 or newer, nothing to install.

```bash
git clone https://github.com/SnnY-cyber/order-api-tests.git
cd order-api-tests
python app.py --reset
```

| Request | What it should do |
|---|---|
| `GET /products` | List the products. No key needed. |
| `POST /orders` | Create an order and return `201` |
| `GET /orders` | List your own orders |
| `GET /orders/{id}` | Show one of your own orders |

## Run the tests

Keep the API running and open a second terminal in the same folder:

```bash
python -m pip install pytest requests
python -m pytest -rx
```

Expected result: 2 passed, 5 xfailed. `xfail` means the test is expected to fail because of a known bug, and `-rx` lists the reason for each one. These tests cover the 4 bugs in notes.md. Bug 2 has two tests: one through the API and one in the database.

A green run does not mean the API has no bugs. When a bug is fixed, its test starts passing and the run turns red until the `xfail` mark is removed.

## Rules

- Everything except `/products` needs an `X-Api-Key` header. The test users are `ayse-key` and `mehmet-key`.
- An order has a `product_id`, a `quantity` of at least 1 and, if you like, a `reference`.
- 10 or more of a product gets a 10% discount.
- Sending the same `reference` again must not create a second order.
- Users can see only their own orders.
