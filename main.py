import hashlib
import os
import re
import secrets
from pathlib import Path
from typing import Annotated

import mysql.connector
from fastapi import FastAPI, HTTPException, Path as ApiPath, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator


BASE_DIR = Path(__file__).resolve().parent
ITERATIONS = 310_000
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

app = FastAPI(title="Users CRUD API", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class UserInput(BaseModel):
    firstname: str = Field(min_length=1, max_length=100)
    lastname: str = Field(min_length=1, max_length=100)
    emailid: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("firstname", "lastname")
    @classmethod
    def name_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Name cannot be blank")
        return value

    @field_validator("emailid")
    @classmethod
    def email_must_be_valid(cls, value: str) -> str:
        value = value.strip().lower()
        if not EMAIL_PATTERN.fullmatch(value):
            raise ValueError("Enter a valid email address")
        return value


def get_connection():
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "curd"),
        )
    except mysql.connector.Error as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Could not connect to MySQL. Check the database settings and server.",
        ) from error


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, ITERATIONS
    )
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${password_hash.hex()}"


def public_user(row: dict) -> dict:
    return {
        "id": row["id"],
        "firstname": row["firstname"],
        "lastname": row["lastname"],
        "emailid": row["emailid"],
    }


def handle_database_error(error: mysql.connector.Error) -> None:
    if error.errno == 1062:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        ) from error
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="The database operation failed.",
    ) from error


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/users")
def list_users():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, firstname, lastname, emailid FROM users ORDER BY id DESC"
        )
        return [public_user(row) for row in cursor.fetchall()]
    except mysql.connector.Error as error:
        handle_database_error(error)
    finally:
        connection.close()


@app.post("/api/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserInput):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO users (firstname, lastname, emailid, password) "
            "VALUES (%s, %s, %s, %s)",
            (user.firstname, user.lastname, user.emailid, hash_password(user.password)),
        )
        connection.commit()
        return {"id": cursor.lastrowid, "message": "User created."}
    except mysql.connector.Error as error:
        connection.rollback()
        handle_database_error(error)
    finally:
        connection.close()


@app.put("/api/users/{user_id}")
def update_user(
    user: UserInput,
    user_id: Annotated[int, ApiPath(gt=0)],
):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE users SET firstname = %s, lastname = %s, emailid = %s, "
            "password = %s WHERE id = %s",
            (
                user.firstname,
                user.lastname,
                user.emailid,
                hash_password(user.password),
                user_id,
            ),
        )
        if cursor.rowcount == 0:
            cursor.execute("SELECT id FROM users WHERE id = %s", (user_id,))
            if cursor.fetchone() is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
                )
        connection.commit()
        return {"message": "User updated."}
    except mysql.connector.Error as error:
        connection.rollback()
        handle_database_error(error)
    finally:
        connection.close()


@app.delete("/api/users/{user_id}")
def delete_user(user_id: Annotated[int, ApiPath(gt=0)]):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
            )
        connection.commit()
        return {"message": "User deleted."}
    except mysql.connector.Error as error:
        connection.rollback()
        handle_database_error(error)
    finally:
        connection.close()
