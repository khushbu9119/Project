import os

# ===========================
# Flask Configuration
# ===========================
SECRET_KEY = "college_lost_found_secret_key"

# ===========================
# MySQL Database Configuration
# ===========================


import os

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DB = os.getenv("MYSQL_DB")


# ===========================
# Upload Configuration
# ===========================
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

# Allowed Image Extensions
ALLOWED_EXTENSIONS = {
    "png",
    "jpg",
    "jpeg",
    "gif",
    "webp"
}

# Maximum Upload Size (10 MB)
MAX_CONTENT_LENGTH = 10 * 1024 * 1024

# Create Upload Folder Automatically
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ===========================
# Item Categories
# ===========================
CATEGORIES = [
    "ID Card",
    "Laptop",
    "Mobile",
    "Wallet",
    "Bag",
    "Bottle",
    "Watch",
    "Books",
    "Keys",
    "Electronics",
    "Other"
]

# ===========================
# Item Status
# ===========================
STATUS_LOST = "Lost"
STATUS_FOUND = "Found"
STATUS_CLAIMED = "Claimed"

# ===========================
# Contact Validation
# ===========================
MIN_PHONE_LENGTH = 10
MAX_PHONE_LENGTH = 10

# ===========================
# Default Admin Login
# (Change these before deployment)
# ===========================
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# ===========================
# Allowed Image MIME Types
# ===========================
ALLOWED_MIME_TYPES = [
    "image/png",
    "image/jpeg",
    "image/jpg",
    "image/gif",
    "image/webp"
]