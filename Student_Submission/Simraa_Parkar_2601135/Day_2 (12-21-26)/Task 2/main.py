from fastapi import FastAPI
import mysql.connector

app = FastAPI()


def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="MySQL_Password",
        database="FastAPI"
    )
    return connection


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