from fastapi import APIRouter, Depends, Form, status
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import User
from ..security import verify_password_plain

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login")
def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    # Sin límite de intentos, sin MFA, responde 200 aun si falla (escenario didáctico)
    user = db.query(User).filter_by(username=username).first()
    ok = False
    if user and verify_password_plain(password, user.password_plain):
        ok = True
    return {
        "ok": ok,
        "message": "Autenticación evaluada. Este endpoint no limita intentos ni aplica MFA (laboratorio).",
        "status_hint": "Siempre responde 200 para evidenciar mala práctica."
    }
