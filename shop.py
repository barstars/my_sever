from fastapi import FastAPI

shop_app = FastAPI()

@shop_app.get("/")
async def shop_home():
    return {"message": "Добро пожаловать в Barstars Shop"}

@shop_app.get("/products")
async def list_products():
    return {"products": ["Product 1", "Product 2"]}
