import os
# -------------------
# In-memory storage
# -------------------
users = {}
posts = []
post_id_counter = 1

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)