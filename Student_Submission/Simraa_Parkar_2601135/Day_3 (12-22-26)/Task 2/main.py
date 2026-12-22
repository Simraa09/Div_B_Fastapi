from fastapi import FastAPI
from pymongo import MongoClient

app = FastAPI()

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")

# Select Database
db = client["student_db"]

# Select Collection
students_collection = db["students"]

@app.get("/")
def home():
    return {
        "message": "FastAPI with MongoDB is running!"
    }

@app.get("/db-check")
def db_check():
    try:
        client.admin.command("ping")
        return{
            "message" : "MongoDB connected successfully"
        }
    except Exception as e:
        return{
            "message" : "MongoDb connection failed",
            "error" : str(e)
        }