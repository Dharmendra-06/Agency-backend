from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..models import User
from ..schemas import LoginRequest, TokenResponse, SignupRequest, SignupResponse
from ..core.security import hash_password
from ..core.security import verify_password
from ..core.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register",response_model=SignupResponse)
def register_user(data: SignupRequest, db: Session = Depends(get_db)):
    # 1. Check existing user
    user = db.query(User).filter(User.email == data.email).first()
    if user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    #2. Hash password 
    hashed_password = hash_password(data.password)

    #3. Create user
    new_user = User(
        username=data.username,
        agency_name=data.agency_name,
        email=data.email,
        hashed_password=hashed_password,
        role="AGENT"  # default role
    )

    db.add(new_user)
    db.commit()

    return {"message": "User registered successfully"}