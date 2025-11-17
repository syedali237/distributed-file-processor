import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
MONGO_DB = os.getenv('MONGO_DB', 'files_db')
RABBITMQ_URL = os.getenv('RABBITMQ_URL', 'amqp://guest:guest@localhost:5672/')
UPLOAD_DIR = Path(os.getenv('UPLOAD_DIR', '/data/uploads'))
PROCESS_DIR = Path(os.getenv('PROCESS_DIR', '/data/processed'))


UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
PROCESS_DIR.mkdir(parents=True, exist_ok=True)