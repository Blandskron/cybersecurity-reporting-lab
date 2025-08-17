from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import User

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users")
def list_users(db: Session = Depends(get_db)):
    # Muestra contraseñas en texto plano (mala práctica intencional para el laboratorio)
    users = db.query(User).all()
    return [{"id": u.id, "username": u.username, "password_plain": u.password_plain} for u in users]
