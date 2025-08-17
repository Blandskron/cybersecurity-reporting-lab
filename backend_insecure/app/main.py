from fastapi import FastAPI
from .db import Base, engine, SessionLocal
from .models import *
from .routes import auth, upload, admin, metrics

app = FastAPI(title="Cybersecurity Reporting Lab API", version="1.0.0")

@app.on_event("startup")
def on_start():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    # usuarios demo inseguros
    if db.query(User).count() == 0:
        db.add_all([User(username="admin", password_plain="admin123"),
                    User(username="user", password_plain="user123")])
        db.commit()
    metrics.seed(db)
    db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth.router)
app.include_router(upload.router)
app.include_router(admin.router)
app.include_router(metrics.router)
