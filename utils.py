import hashlib
from werkzeug.utils import secure_filename
import os

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'doc', 'docx'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def calculate_file_hash(file_path):
    """Calculate SHA-256 hash of a file"""
    sha256_hash = hashlib.sha256()
    
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    
    return sha256_hash.hexdigest()

def calculate_string_hash(text):
    """Calculate SHA-256 hash of a string"""
    return hashlib.sha256(text.encode()).hexdigest()

def format_timestamp(iso_timestamp):
    """Format ISO timestamp to readable format"""
    from datetime import datetime
    dt = datetime.fromisoformat(iso_timestamp)
    return dt.strftime('%Y-%m-%d %H:%M:%S')