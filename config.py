import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CACHE_DIR = DATA_DIR / "cache"

# Static and template directories
STATIC_DIR = BASE_DIR / "static"
TEMPLATE_DIR = BASE_DIR / "templates"

# Upload settings
UPLOAD_FOLDER = RAW_DATA_DIR
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls', 'json'}

# Flask settings
SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
DEBUG = True

# Cache settings
CACHE_TIMEOUT = 3600  # 1 hour

# Analysis settings
MAX_COLUMNS_DISPLAY = 50
MAX_ROWS_PREVIEW = 1000
CORRELATION_THRESHOLD = 0.7

# Visualization settings
PLOT_HEIGHT = 500
PLOT_WIDTH = 800
COLOR_PALETTE = 'viridis'

def create_directories():
    """Create all necessary directories if they don't exist"""
    directories = [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        CACHE_DIR,
        STATIC_DIR / 'css',
        STATIC_DIR / 'js',
        STATIC_DIR / 'images',
        TEMPLATE_DIR
    ]
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)