from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Практика: request body")


class PurchaseRequest(BaseModel):
    product_name: str
    price: int
    quantity: int = 1


@app.post("/purchase")
def calculate_purchase(purchase: PurchaseRequest):
    total_price = purchase.price * purchase.quantity

    return {
        "product_name": purchase.product_name,
        "price": purchase.price,
        "quantity": purchase.quantity,
        "total_price": total_price,
    }