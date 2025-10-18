from pymongo import MongoClient
from .config import load_settings


settings = load_settings()
client = MongoClient(settings.mongo_uri)
db = client[settings.mongo_db_name]

# Collections
users_col = db["users"]
files_col = db["files"]
queries_col = db["queries"]

# Ensure indexes
users_col.create_index("email", unique=True)
files_col.create_index("user_id")
queries_col.create_index("user_id")


