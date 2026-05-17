from motor.motor_asyncio import AsyncIOMotorClient

from app.core.config import settings


mongo_client = AsyncIOMotorClient(settings.MONGO_DATABASE_URL)

mongo_database = mongo_client[settings.MONGO_DATABASE_NAME]

posts_collection = mongo_database["posts"]


def close_mongo_connection():
    mongo_client.close()
