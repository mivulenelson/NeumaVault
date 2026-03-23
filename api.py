from fastapi import FastAPI, UploadFile, File, Response
import os

app = FastAPI()
UPLOAD_DIR = "vault_storage"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
async def root():
    return {"status": "Security API is Online"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    return {"status": "SUCCESS", "filename": file.filename}

from fastapi.responses import Response

@app.get("/download/{filename}")
async def download_file(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
        return Response(status_code=404)

    with open(file_path, "rb") as f:
        encrypted_blob = f.read()
        
    return Response(content=encrypted_blob, media_type="application/octet-stream")

@app.get("/files")
async def list_files():
    files = []
    if os.path.exists(UPLOAD_DIR):
        files = os.listdir(UPLOAD_DIR)
    # Filter for only .enc files for security/cleanliness
    encrypted_files = [f for f in files if f.endswith(".enc")]
    return {"files": encrypted_files}