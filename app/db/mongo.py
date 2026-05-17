from pymongo import MongoClient
from pymongo.database import Database

from app.core.config import get_settings


settings = get_settings()

mongo_client = MongoClient(settings["mongo_database_url"], serverSelectionTimeoutMS=5000)
mongo_db = mongo_client[settings["mongo_database_name"]]


def get_mongo_db() -> Database:
    return mongo_db


def close_mongo_connection() -> None:
    mongo_client.close()
