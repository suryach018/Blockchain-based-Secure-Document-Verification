import os

class Config:
    # Flask Configuration
    SECRET_KEY = 'your-secret-key-change-this'
    DEBUG = True
    
    # Upload Configuration
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Blockchain Configuration
    BLOCKCHAIN_DIFFICULTY = 2  # Number of leading zeros required in hash
    
    # Ensure upload folder exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)