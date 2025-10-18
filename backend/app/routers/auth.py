from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from bson import ObjectId

from ..database import users_col
from ..schemas import UserCreate, UserOut, Token
from ..utils.auth import hash_password, verify_password, create_access_token
from ..utils.auth import get_current_user_id


router = APIRouter(prefix="/auth", tags=["auth"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


@router.post("/register", response_model=UserOut)
def register(user: UserCreate):
    existing = users_col.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    password_hash = hash_password(user.password)
    doc = {
        "name": user.name,
        "email": user.email,
        "password_hash": password_hash,
        "created_at": datetime.utcnow(),
    }
    result = users_col.insert_one(doc)
    created = users_col.find_one({"_id": result.inserted_id})
    created["_id"] = str(created["_id"])  # serialize
    return created


@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users_col.find_one({"email": form_data.username})
    if not user or not verify_password(form_data.password, user.get("password_hash", "")):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(str(user["_id"]))
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me")
def me(user_id: str = Depends(get_current_user_id)):
    return {"user_id": user_id}


