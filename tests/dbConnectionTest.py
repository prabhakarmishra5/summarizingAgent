import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

username = os.getenv("MONGODB_USERNAME")
password = os.getenv("MONGODB_PASSWORD")
host = os.getenv("MONGODB_HOST")
cluster = os.getenv("MONGODB_CLUSTER")

if not username:
    raise ValueError("MONGODB_USERNAME is not set")

if not password:
    raise ValueError("MONGODB_PASSWORD is not set")

if not host:
    raise ValueError("MONGODB_HOST is not set")

if not cluster:
    raise ValueError("MONGODB_CLUSTER is not set")

username = quote_plus(username)
password = quote_plus(password)

uri = (
    f"mongodb+srv://{username}:{password}"
    f"@{host}/?appName={cluster}"
)

client = MongoClient(uri)

client.admin.command("ping")

print("MongoDB Atlas connection successful!")