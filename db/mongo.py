import os
from pymongo import MongoClient
from dotenv import load_dotenv


load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME")
COLLECTION_NAME_1 = os.getenv("MONGO_COLLECTION_1")
COLLECTION_NAME_2 = os.getenv("MONGO_COLLECTION_2")

client = MongoClient(MONGO_URI)
mongo_db = client[MONGO_DB_NAME]
 
 
def get_mongo_db():
    return mongo_db

def get_collection():
    db = get_mongo_db()
    return db[COLLECTION_NAME_1, COLLECTION_NAME_2]