from fastapi import FastAPI, HTTPException as httpexception
app = FastAPI()

@app.get("/")
def root_url():
    return {"message": "Welcome to FastAPI!"}

@app.get("/sub")
def sub_url():
    return {"message": "Welcome to the sub page!"}

users = {
    "1": {
        "name": "Siva",
        "orders":{
            101:{"item": "Laptop", "price": 50000},
            102:{"item":"Mouse","price": 500}
        }
        
        },
    "2": {
        "name": "Krishna",
          "orders":{
            201:{"item": "Macbook", "price": 10000},
            202:{"item":"Iphone","price": 50000}
        }
          }
}

@app.get("/user/{user_id}/order/{order_id}")
def get_users(user_id:str, order_id:int):
    if user_id not in users:
        raise httpexception(status_code=404, detail="User was not found")
    if order_id not in users[user_id]["orders"]:
        raise httpexception(status_code=404, detail="Order was not found")
    return users[user_id]["orders"][order_id]

