import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse

router = APIRouter(tags=["upload"])

UPLOAD_DIR = "/app/uploads"

@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    # Sin validación MIME, sin restricción de extensión, sin autenticación (didáctico)
    dest = os.path.join(UPLOAD_DIR, file.filename)
    with open(dest, "wb") as f:
        f.write(await file.read())
    return {"ok": True, "saved_as": file.filename, "note": "No hay validaciones; escenario de riesgo simulado."}

@router.get("/uploads/{filename}")
def get_upload(filename: str):
    path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Archivo no encontrado")
    # Sirve cualquier archivo subido (riesgo simulado)
    return FileResponse(path)
