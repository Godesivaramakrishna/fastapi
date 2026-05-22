from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field , EmailStr

app = FastAPI()

user_details = {}
count_id = 1

class User(BaseModel):
    name: str = Field(..., min_length=3, max_length=24)
    phone: int = Field(..., gt=999999999, lt=10000000000)
    email: EmailStr
@app.post("/users")
def create_user(user: User):
    global count_id

    user_details[count_id] = user
    response = {
        "message": f"User created successfully",
        "user_id": count_id,
        "user" : user_details[count_id]

    }

    count_id+=1
    return response

@app.get("/users")
def get_users():
    if not user_details:
        raise HTTPException(status_code=404, detail="No users found") 
    return user_details

@app.get("/user/{user_id}")
def get_single_user(user_id:int):
    if user_id not in user_details:
        raise HTTPException(status_code=404,detail="User Not Found")
    return user_details[user_id]

@app.put("/user/{user_id}")
def update_user(user_id:int,user:User):
    if user_id not in user_details:
        raise HTTPException(status_code=404,detail="User Not Found")
    user_details[user_id] = user
    return {"message": "User updated successfully", "user":user}

@app.delete("/user/{user_id}")
def delete_user(user_id:int):
    if user_id not in user_details:
        raise HTTPException(status_code=404,detail="User not found")
    delete = user_details.pop(user_id)
    return {"message":"User deleted successfully","user":delete}
