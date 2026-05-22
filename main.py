from fastapi import FastAPI , Depends, Form, HTTPException,File,UploadFile
from sqlmodel import SQLModel, create_engine, Session,select
from contextlib import asynccontextmanager
from typing import Annotated
from passlib.context import CryptContext
from models import User, CreateUser, loginUser
import os, shutil

#JWT related imports
from jose import jwt,JWTError
from datetime import datetime, timedelta,timezone
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm


DATABASE_URL  = "sqlite:///./users.db"
engine = create_engine(DATABASE_URL, echo=True)

@asynccontextmanager
async def lifesapan(app:FastAPI):
    SQLModel.metadata.create_all(engine)
    yield
app = FastAPI(lifespan=lifesapan)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
#key setup for JWT token generation and verification
SECRET_KEY = "MY_SECRET_KEY"
AlGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

#creating access tocken 
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

#to verify the access token
def to_verifify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
def current_user(token: Annotated[str, Depends(oauth2_scheme)], session: SessionDep):
    payload = to_verifify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = session.exec(select(User).where(User.email == payload.get("sub"))).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
#Auth
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password:str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password:str, hashed_password:str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

@app.post("/register")
def register(user_data:CreateUser, session:SessionDep):
    if session.exec(select(User).where(User.email == user_data.email)).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_pwd = hash_password(user_data.password)
    user = User(name=user_data.name, email=user_data.email, phone=user_data.phone, hashed_password=hashed_pwd)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@app.post("/login")
def login(login_user:loginUser, session:SessionDep):
    user = session.exec(select(User).where(User.email == login_user.email)).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email or password")
    pwd = verify_password(login_user.password, user.hashed_password) 
    if not pwd:
        raise HTTPException(status_code=400, detail="Invalid email or password")
    
    return user




















""" @app.post("/createuser")
def create_user(user:CreateUser, session:SessionDep):
    new_user = User.model_validate(user)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

@app.get("/users",response_model = list[User])
def get_users(session:SessionDep):
    users = session.exec(select(User)).all()
    if not users:
        raise HTTPException(status_code=404, detail="No users found")
    return users
    
@app.get("/users/{user_id}",response_model = User)
def get_user(user_id:int, session:SessionDep):
    user = session.get(User,user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

#to update user details
@app.put("/users/{user_id}",response_model = User)
def update_user(user_id:int,update:CreateUser, session:SessionDep):
    user = session.get(User,user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.name = update.name
    user.email = update.email
    user.phone = update.phone
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@app.delete("/users/{user_id}")
def delete_user(user_id:int, session:SessionDep):
    user = session.get(User,user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"detail": "User deleted successfully"}
"""
#The above code is commented why beacuse in this same code i use to write file upload with form data

""" UPLOAD_DIRS = "uploads/"
os.makedirs(UPLOAD_DIRS, exist_ok=True)


@app.post("/createuser", response_model=User)
def usrecreate(
    session: SessionDep,
    name: str = Form(...),
    phone: int = Form(...),
    email: str = Form(...),
    file: UploadFile = File(...),
    ):
    user_data = {"name": name, "phone": phone, "email": email}
    validated = CreateUser.model_validate(user_data)

    file_path = os.path.join(UPLOAD_DIRS, file.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    user = User(**validated.model_dump(), file_path=f"{UPLOAD_DIRS}/{file.filename}")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user
"""