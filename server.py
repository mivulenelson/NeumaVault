from fastapi import FastAPI, UploadFile, File
from tasks import save_encrypted_file

app = FastAPI()

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()

    # hand off task to celery worker immediately
    task = save_encrypted_file.delay(file.filename, content) # type: ignore
    return {"status": "Task Queued", "task_id": task.id}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

