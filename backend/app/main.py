import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from .config import UPLOAD_DIR
from .db import db
from .producer import Producer
from ..model.schemas import UploadResponse, StatusResponse

app = FastAPI()
app.add_middleware(CORSMiddleware,
    allow_origins=['http://localhost:3000'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

producer = Producer()

@app.post('/upload', response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    task_id = str(uuid.uuid4())
    filename = f"{task_id}_{file.filename}"
    dest = UPLOAD_DIR / filename
    try:
        with dest.open('wb') as f:
            while True:
                chunk = await file.read(1024*1024)
                if not chunk:
                    break
        f.write(chunk)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    # insert task in MongoDB
    task_doc = {
    '_id': task_id,
    'filename': file.filename,
    'filepath': str(dest),
    'status': 'queued',
    }
    await db.tasks.insert_one(task_doc)

    # publish to rabbitmq
    message = {'task_id': task_id, 'filepath': str(dest), 'filename': file.filename}
    producer.publish(message)

    return UploadResponse(task_id=task_id, filename=file.filename, status='queued')


@app.get('/status/{task_id}', response_model=StatusResponse)
async def get_status(task_id: str):
    doc = await db.tasks.find_one({'_id': task_id})
    if not doc:
        raise HTTPException(status_code=404, detail='Task not found')
    return StatusResponse(task_id=task_id, status=doc.get('status', 'unknown'), result=doc.get('result'))


@app.on_event('shutdown')
def shutdown_event():
    try:
        producer.close()
    except Exception:
        pass