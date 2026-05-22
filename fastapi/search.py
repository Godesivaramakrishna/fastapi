from fastapi import FastAPI
from typing import Optional
app = FastAPI()


products = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "price": 999.99},
    {"id":2, "name": "Smartphone", "category": "Electronics", "price": 499.99},
    {"id":3, "name": "Headphones", "category": "products", "price": 199.59},
    {"id":4, "name": "Smartwatch", "category": "products", "price": 299.99},
    {"id":5, "name": "Charger", "category": "products", "price": 399.99},
]

@app.get("/products")
def search_products(category: Optional[str] = None, max_price: Optional[float] = None):
    filter_products = products
    if category:
        filter_products = [p for p in filter_products if p["category"].lower() == category.lower()]
    if max_price:
        filter_products = [p for p in filter_products if p["price"] <= max_price]
    return filter_products
#output ravale anti http://127.0.0.1:8000/products edi type chaye last lo /products ani easti vastundi
# neku category and max_price ivvali ante http://127.0.0.1:8000/products?category=electronics products tarvata ? mark compulsary and category=electronics ivali 
# max_price ivvali ante http://127.0.0.1:8000/products?category=electronics&max_price=500 ekkada mana products ni filter chestunnam and category and max_price ivvali ante & mark use cheyyali chasaka nenu naku nachina price eacha
