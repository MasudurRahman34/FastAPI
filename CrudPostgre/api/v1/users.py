from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.user import UserCreate, UserResponses
from services import user_service


router = APIRouter()


@router.post("/", response_model=UserResponses)
def create(user: UserCreate, db: Session = Depends(get_db)):
    new_user = user_service.create_user(db, user)
    return new_user


@router.get("/", response_model=list[UserResponses])
def read(db: Session = Depends(get_db)):
    all_user = user_service.get_users(db)
    return all_user


@router.get("/{user_id}", response_model=UserResponses)
def read_single_user(user_id: int, db: Session = Depends(get_db)):
    user = user_service.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponses)
def update(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    updated_user = user_service.update_user(db, user_id, user)

    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")

    return updated_user


@router.delete("/{user_id}")
def delete(user_id: int, db: Session = Depends(get_db)):
    user = user_service.delete_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}
