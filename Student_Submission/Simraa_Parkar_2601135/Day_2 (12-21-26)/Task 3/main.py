from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

# Connect to MySQL database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="45947",
        database="FastAPI"
    )

# GET API - Check MySQL database connection
@app.get("/db-check")
def check_database():
    try:
        connection = get_db_connection()
        if connection.is_connected():
            connection.close()
            return {
                "status": "success",
                "message": "MySQL connected successfully"
            }

    except mysql.connector.Error as error:
        return {
            "status": "error",
            "message": str(error)
        }


# ========================================================================


# Pydantic model to define student details
class Student(BaseModel):
    name: str
    email: str
    course: str

# POST API - CREATE Operation
# Add a new student to the database
@app.post("/students", status_code=201)
def create_student(student: Student):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
    """

    values = (
        student.name,
        student.email,
        student.course
    )

    cursor.execute(query, values)
    connection.commit()
    student_id = cursor.lastrowid
    cursor.close()
    connection.close()

    return {
        "message": "Student created successfully",
        "student_id": student_id
    }


# ========================================================================


# GET API - READ Operation
# Display all students from the database
@app.get("/students")
def get_students():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM students"
    cursor.execute(query)

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "students": students
    }


# ========================================================================
