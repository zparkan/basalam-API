# Online Shop API

A REST API for an online marketplace, built with **FastAPI**, **PostgreSQL** and **SQLAlchemy 2.0**.

## Implemented endpoints

| Method | Path | Access | Description |
|--------|------|--------|-------------|
| POST | `/v1/auth/register` | public | Register (also creates an empty cart) |
| POST | `/v1/auth/login` | public | Login, returns a JWT token |
| GET | `/v1/users/me` | login | Current user info |
| POST | `/v1/stores` | login | Create a store |
| POST | `/v1/stores/{store_id}/products` | store owner | Add a product to a store |
| GET | `/v1/products` | public | List products (`q`, `sort`, `page`, `limit`) |
| GET | `/v1/products/{product_id}` | public | Product details |

## Setup

1. Install PostgreSQL and create a database named `shop_db`.
2. Clone the repo and create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Linux/macOS: source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill it in:
   ```
   DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/shop_db
   SECRET_KEY=any-long-random-string
   ```
4. Run:
   ```bash
   uvicorn app.main:app --reload
   ```
5. Open http://127.0.0.1:8000/docs (Swagger UI). Tables are created automatically on startup.

## Project structure

```
app/
├── main.py            # app creation, routers, create_all
├── dependencies.py    # get_current_user (JWT auth)
├── core/              # database connection, password hashing, token creation
├── models/            # SQLAlchemy models (one file per table group)
├── schemas/           # Pydantic request/response schemas
└── routers/           # API endpoints (auth, users, stores, products)
```

Database design: see the ERD of the project (users, stores, products, carts, cart_items, orders, order_items).