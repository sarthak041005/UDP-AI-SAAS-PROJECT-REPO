import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Upload Folder
UPLOAD_FOLDER = "uploads"

# ChromaDB Directory
VECTOR_DB_PATH = "vector_db"

# Database
DATABASE_URL = "sqlite:///tickit.db"

# Maximum Upload Size (20 MB)
MAX_UPLOAD_SIZE = 20 * 1024 * 1024

# Supported File Types
SUPPORTED_FILES = [
    ".pdf",
    ".docx",
    ".txt",
    ".png",
    ".jpg",
    ".jpeg"
]