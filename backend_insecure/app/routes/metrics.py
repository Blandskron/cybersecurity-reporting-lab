from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Incident
import os

router = APIRouter(prefix="/metrics", tags=["metrics"])

class IncidentIn(BaseModel):
    kind: str
    description: str

@router.post("/incidents")
def add_incident(inc: IncidentIn, db: Session = Depends(get_db)):
    obj = Incident(kind=inc.kind, description=inc.description)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {"ok": True, "id": obj.id}

@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    # Resumen simple: total por tipo y total general
    rows = db.query(Incident).all()
    total = len(rows)
    by_kind = {}
    for r in rows:
        by_kind[r.kind] = by_kind.get(r.kind, 0) + 1
    return {"total_incidents": total, "by_kind": by_kind}

def seed(db: Session):
    # Semilla opcional para simular reducción de incidentes
    if os.getenv("INCIDENT_SEED", "false").lower() == "true":
        if db.query(Incident).count() == 0:
            samples = [
                Incident(kind="login_bruteforce", description="Intentos múltiples fallidos"),
                Incident(kind="login_bruteforce", description="Ataque automatizado detectado"),
                Incident(kind="upload_abuse", description="Carga de archivo sospechoso"),
                Incident(kind="upload_abuse", description="Script malicioso bloqueado por WAF simulado"),
            ]
            db.add_all(samples)
            db.commit()
