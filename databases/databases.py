from backend.configurations import mongo_uri
from pymongo import MongoClient

client = MongoClient(mongo_uri)
db = client["whatsapp_db"]
collection = db["messages"]