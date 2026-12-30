# Order API tests

I'm testing a small order API, first by hand, then with pytest and SQL. The API was made for practice and has bugs in it on purpose. The ones I found by hand are in [notes.md](notes.md). Each of them now has a pytest test. SQL checks come next.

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
python -m pytest test_orders.py
```

Expected result: 2 passed, 4 failed. Each failing test catches one of the bugs in notes.md, and it stays red until that bug is fixed.

## Rules

- Everything except `/products` needs an `X-Api-Key` header. The test users are `ayse-key` and `mehmet-key`.
- An order has a `product_id`, a `quantity` of at least 1 and, if you like, a `reference`.
- 10 or more of a product gets a 10% discount.
- Sending the same `reference` again must not create a second order.
- Users can see only their own orders.
