import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env.local first (for local dev), fallback to .env (for Docker)
load_dotenv('.env.local')
load_dotenv()

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
MONGO_DB = os.getenv('MONGO_DB', 'files_db')
RABBITMQ_URL = os.getenv('RABBITMQ_URL', 'amqp://guest:guest@localhost:5672/')

# Use local directories for development, Docker paths in containers
BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = Path(os.getenv('UPLOAD_DIR', str(BASE_DIR / 'uploads')))
PROCESS_DIR = Path(os.getenv('PROCESS_DIR', str(BASE_DIR / 'processed')))


UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
PROCESS_DIR.mkdir(parents=True, exist_ok=True)