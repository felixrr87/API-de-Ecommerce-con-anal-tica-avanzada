from fastapi import APIRouter
from app.db import db

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/sales/summary")
def sales_summary():
    df = db.get_dataframe()

    total_sales = (df["price"] * df["quantity"]).sum()
    total_orders = df["order_id"].nunique()
    avg_ticket = total_sales / total_orders

    return {
        "total_sales": round(float(total_sales), 2),
        "total_orders": int(total_orders),
        "average_ticket": round(float(avg_ticket), 2)
    }

@router.get("/top-products")
def top_products(limit: int = 5):
    df = db.get_dataframe()

    top = (
        df.groupby("product_category")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(limit)
    )

    return top.to_dict()
