from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel

app = FastAPI()


client = MongoClient("mongodb://localhost:27017/")
db = client["student_db"]
students_collection = db["students"]

# GET API - Check MongoDB database connection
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


# ========================================================================


# Pydantic model to define student details
class Student(BaseModel):
    name: str
    email: str
    course: str


class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None


# Helper function to format student data for response
def format_student(student):

    return {
        "id": str(student["_id"]),
        "name": student["name"],
        "email": student["email"],
        "course": student["course"]
    }


# ========================================================================


# POST API - CREATE Operation
# Add a new student to the database
@app.post("/students")
def create_student(student: Student):

    student_data = student.model_dump()

    result = students_collection.insert_one(student_data)

    return {
        "message": "Student created successfully",
        "student_id": str(result.inserted_id)
    }


# ========================================================================


# GET API - READ Operation
# Display all students from the database
@app.get("/students")
def get_students():

    students = students_collection.find()

    result = []

    for i in students:
        result.append(format_student(i))

    return result


# ========================================================================

