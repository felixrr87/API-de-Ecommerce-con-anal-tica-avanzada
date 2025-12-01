# API-de-Ecommerce-con-anal-tica-avanzada
API de Ecommerce con analítica avanzada
# Ecommerce Analytics API

API para análisis, ventas, productos y KPIs de un ecommerce.

## Stack
- Python 3.12
- FastAPI
- SQLAlchemy + SQLite
- Pandas

## Endpoints

### Products
- `GET /products/` → devuelve productos (`id`, `name`, `price`)

### Customers
- `GET /customers/` → todos los clientes
- `GET /customers/{customer_id}` → cliente por id
- `POST /customers/` → crear cliente (`country`, `payment_method`)
- `DELETE /customers/{customer_id}` → borrar cliente

### Analytics
- `GET /analytics/sales/summary` → resumen de ventas
- `GET /analytics/top-products?limit=5` → top productos vendidos

### Home
- `GET /` → test API

## Cómo correrlo
```bash
git clone <tu_repo>
cd ecommerce_api
pip install -r requirements.txt
uvicorn app.main:app --reload
