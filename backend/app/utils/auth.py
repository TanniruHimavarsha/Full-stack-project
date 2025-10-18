from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from ..config import load_settings
from ..database import users_col


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
settings = load_settings()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def create_access_token(subject: str, expires_delta: Optional[timedelta] = None) -> str:
    expire_minutes = settings.access_token_expire_minutes
    expire = datetime.now(timezone.utc) + (
        expires_delta if expires_delta else timedelta(minutes=expire_minutes)
    )
    payload = {"sub": subject, "exp": expire}
    encoded_jwt = jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[str]:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload.get("sub")
    except JWTError:
        return None


def get_current_user_id(token: str = Depends(oauth2_scheme)) -> str:
    subject = decode_access_token(token)
    if not subject:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    # optionally check user existence
    if not users_col.find_one({"_id": __import__("bson").ObjectId(subject)}):
        raise HTTPException(status_code=401, detail="User not found")
    return subject


