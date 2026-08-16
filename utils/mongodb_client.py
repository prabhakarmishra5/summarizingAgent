import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()


def get_mongodb_client() -> MongoClient:
    """Create and return a MongoDB Atlas client."""
    username = os.getenv("MONGODB_USERNAME")
    password = os.getenv("MONGODB_PASSWORD")
    host = os.getenv("MONGODB_HOST")

    if not username:
        raise ValueError("MONGODB_USERNAME is not configured")

    if not password:
        raise ValueError("MONGODB_PASSWORD is not configured")

    if not host:
        raise ValueError("MONGODB_HOST is not configured")

    encoded_username = quote_plus(username)
    encoded_password = quote_plus(password)

    uri = (
        f"mongodb+srv://{encoded_username}:{encoded_password}"
        f"@{host}/?appName=Cluster0"
    )

    return MongoClient(uri)


def get_researcher_collection():
    """Return the MongoDB collection used by the Research Agent."""
    client = get_mongodb_client()

    database_name = os.getenv("MONGODB_DATABASE")
    collection_name = os.getenv("MONGODB_COLLECTION")

    if not database_name:
        raise ValueError("MONGODB_DATABASE is not configured")

    if not collection_name:
        raise ValueError("MONGODB_COLLECTION is not configured")

    database = client[database_name]

    return database[collection_name]