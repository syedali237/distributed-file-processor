import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv('../backend/.env')

RABBITMQ_URL = os.getenv('RABBITMQ_URL')
MONGO_URI = os.getenv('MONGO_URI')
MONGO_DB = os.getenv('MONGO_DB')
PROCESS_DIR = Path(os.getenv('PROCESS_DIR', '/data/processed'))
PROCESS_DIR.mkdir(parents=True, exist_ok=True)