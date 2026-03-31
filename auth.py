from pymongo import MongoClient
import hashlib

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    client.server_info()  # force connection
except Exception as e:
    print("MongoDB Connection Failed:", e)

db = client["soc_dashboard"]
users = db["users"]

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def signup(username, password):
    if users.find_one({"username": username}):
        return False
    
    users.insert_one({
        "username": username,
        "password": hash_password(password)
    })
    return True

def login(username, password):
    return users.find_one({
        "username": username,
        "password": hash_password(password)
    })