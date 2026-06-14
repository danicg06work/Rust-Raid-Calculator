import os

from fastapi import FastAPI
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = FastAPI(title="Fullstack API", version="1.0.0")

mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
app_db_name = os.getenv("APP_DB_NAME", "appdb")
client = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)
db = client[app_db_name]


@app.get("/api")
def api_root():
    return {"message": "FastAPI is running"}


@app.get("/api/health")
def health_check():
    mongo_ok = False
    try:
        client.admin.command("ping")
        mongo_ok = True
    except PyMongoError:
        mongo_ok = False

    return {
        "status": "ok",
        "backend": "fastapi",
        "database": "mongodb",
        "mongo_connected": mongo_ok,
    }
