# User CRUD Manager

A complete full-stack CRUD application built with FastAPI, MySQL, HTML, CSS, and vanilla JavaScript. It provides a responsive single-page interface for creating, reading, updating, and deleting user records.

## Features

- Create users with first name, last name, email, and password
- View all users in a responsive table
- Update existing user details and replace the password
- Delete users with browser confirmation
- Validate request data using Pydantic
- Hash passwords with PBKDF2-SHA256 and a unique salt
- Prevent duplicate email addresses with a MySQL unique constraint
- Inspect and test API requests using Swagger UI
- Display API and validation errors in the browser

## Technology Stack

| Layer | Technology | Purpose |
| --- | --- | --- |
| Frontend | HTML5 and CSS3 | Page structure and responsive styling |
| Frontend logic | JavaScript, Fetch API | Form handling and HTTP requests |
| Backend | Python 3 and FastAPI | REST API and request validation |
| Database | MySQL | Persistent user records |
| Database driver | mysql-connector-python | Python/MySQL communication |
| Server | Uvicorn | ASGI application server |

## Project Structure

```text
CRUD-tasks-using-html-js-python-mysql-without-AI/
|-- main.py               # FastAPI application and CRUD endpoints
|-- schema.sql            # Database and users-table creation script
|-- requirements.txt      # Python dependencies
|-- static/
|   |-- index.html        # Single-page user interface
|   |-- app.js            # Fetch calls and UI interactions
|   `-- styles.css        # Responsive application styles
|-- README.md
|-- PROJECT_INTERVIEW_QA.md
`-- PYTHON_FULLSTACK_INTERVIEW_QA.md
```

## Prerequisites

Install these tools before running the project:

- Python 3.10 or newer
- MySQL Server 8.0 or newer
- MySQL client or MySQL Workbench
- Git (optional, for cloning)

Verify Python and MySQL:

```powershell
python --version
mysql --version
```

Windows users can start MySQL using MySQL Workbench or the Windows Services application. On Linux, a typical service command is:

```bash
sudo systemctl start mysql
```

## Installation

### 1. Download or clone the project

```bash
git clone https://github.com/sanika-kumbar/CRUD-tasks-using-html-js-python-mysql-without-AI.git
cd CRUD-tasks-using-html-js-python-mysql-without-AI
```

If you already downloaded a ZIP archive, extract it and open a terminal inside the project directory.

### 2. Create a Python virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Create the MySQL database and table

Option A - command line:

```bash
mysql -u root -p < schema.sql
```

Option B - MySQL Workbench or MySQL Shell:

1. Open `schema.sql`.
2. Execute the complete script.
3. Confirm that a database named `curd` and a table named `users` exist.

The schema creates the following table:

```sql
CREATE TABLE users (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  firstname VARCHAR(100) NOT NULL,
  lastname VARCHAR(100) NOT NULL,
  emailid VARCHAR(255) NOT NULL,
  password VARCHAR(255) NOT NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uq_users_emailid (emailid)
);
```

You can inspect the current records:

```sql
USE curd;
SELECT id, firstname, lastname, emailid FROM users;
```

## Database Configuration

The application reads these environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `DB_HOST` | `localhost` | MySQL server host |
| `DB_PORT` | `3306` | MySQL server port |
| `DB_USER` | `root` | MySQL user |
| `DB_PASSWORD` | empty string | MySQL password |
| `DB_NAME` | `curd` | Database name |

PowerShell:

```powershell
$env:DB_HOST = "localhost"
$env:DB_PORT = "3306"
$env:DB_USER = "root"
$env:DB_PASSWORD = "your_mysql_password"
$env:DB_NAME = "curd"
```

Command Prompt:

```bat
set DB_HOST=localhost
set DB_PORT=3306
set DB_USER=root
set DB_PASSWORD=your_mysql_password
set DB_NAME=curd
```

macOS/Linux:

```bash
export DB_HOST=localhost
export DB_PORT=3306
export DB_USER=root
export DB_PASSWORD='your_mysql_password'
export DB_NAME=curd
```

Environment values apply only to the terminal session. The application does not automatically read a `.env` file.

For a shared development setup, you can create a local `.env` file and use a package such as `python-dotenv`, but that package is not included in `requirements.txt`. Environment variables shown above work without it.

## Run the Application

Start Uvicorn from the project directory:

```bash
python -m uvicorn main:app --reload
```

Open:

- Application: http://127.0.0.1:8000/
- Swagger API docs: http://127.0.0.1:8000/docs
- Alternative ReDoc docs: http://127.0.0.1:8000/redoc

To use another port:

```bash
python -m uvicorn main:app --reload --port 8001
```

Then open http://127.0.0.1:8001/.

## REST API Reference

| Method | Endpoint | Purpose | Success status |
| --- | --- | --- | --- |
| `GET` | `/api/users` | Return all users | `200 OK` |
| `POST` | `/api/users` | Create a user | `201 Created` |
| `PUT` | `/api/users/{id}` | Update a user | `200 OK` |
| `DELETE` | `/api/users/{id}` | Delete a user | `200 OK` |

The request body for create and update operations is:

```json
{
  "firstname": "Aarav",
  "lastname": "Patil",
  "emailid": "aarav@example.com",
  "password": "StrongPass123"
}
```

Validation rules:

- First name: 1-100 characters, cannot contain only whitespace
- Last name: 1-100 characters, cannot contain only whitespace
- Email: 3-255 characters and a valid basic email pattern
- Password: 8-128 characters
- Email: unique within the `users` table

Example create request:

```bash
curl -X POST "http://127.0.0.1:8000/api/users" \
  -H "Content-Type: application/json" \
  -d "{\"firstname\":\"Aarav\",\"lastname\":\"Patil\",\"emailid\":\"aarav@example.com\",\"password\":\"StrongPass123\"}"
```

PowerShell equivalent:

```powershell
$body = @{
  firstname = "Aarav"
  lastname = "Patil"
  emailid = "aarav@example.com"
  password = "StrongPass123"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/users" `
  -ContentType "application/json" -Body $body
```

Example list, update, and delete requests:

```bash
curl "http://127.0.0.1:8000/api/users"

curl -X PUT "http://127.0.0.1:8000/api/users/1" \
  -H "Content-Type: application/json" \
  -d "{\"firstname\":\"Aarav\",\"lastname\":\"Sharma\",\"emailid\":\"aarav@example.com\",\"password\":\"NewStrong123\"}"

curl -X DELETE "http://127.0.0.1:8000/api/users/1"
```

## Implementation Overview

### Frontend

`static/index.html` defines the form and user table. `static/app.js` sends requests to the FastAPI backend using `fetch()` and updates the page without reloading.

```javascript
async function request(url, options = {}) {
  const response = await fetch(url, {
    ...options,
    headers: { "Content-Type": "application/json", ...options.headers },
  });

  const result = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(result.detail || "Request failed.");
  }
  return result;
}
```

The frontend:

1. Loads `GET /api/users` when the page starts.
2. Uses `POST /api/users` when adding a record.
3. Uses `PUT /api/users/{id}` when editing a record.
4. Uses `DELETE /api/users/{id}` after confirmation.

### FastAPI Models

Pydantic validates the JSON body before the endpoint executes:

```python
class UserInput(BaseModel):
    firstname: str = Field(min_length=1, max_length=100)
    lastname: str = Field(min_length=1, max_length=100)
    emailid: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)
```

### Database Connection

The application creates a MySQL connection for each request and closes it in a `finally` block:

```python
connection = get_connection()
try:
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, firstname, lastname, emailid FROM users ORDER BY id DESC"
    )
    return [public_user(row) for row in cursor.fetchall()]
finally:
    connection.close()
```

The list query intentionally excludes the password column.

### Password Hashing

Each password is protected with a random 16-byte salt and 310,000 PBKDF2-HMAC-SHA256 iterations:

```python
def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, ITERATIONS
    )
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${password_hash.hex()}"
```

The stored format is `algorithm$iterations$salt$hash`. The application currently does not implement password verification or authentication.

## CRUD Data Flow

```text
Browser form
    -> JavaScript fetch request
    -> FastAPI route
    -> Pydantic validation
    -> Parameterized MySQL SQL
    -> Commit or rollback
    -> JSON response
    -> JavaScript status/table update
```

## Status Codes and Errors

| Situation | Status code | Meaning |
| --- | --- | --- |
| User added | `201` | Record inserted |
| Valid read/update/delete | `200` | Operation succeeded |
| Invalid request body | `422` | Pydantic validation failed |
| Duplicate email | `409` | Unique constraint conflict |
| User ID missing | `404` | Record not found |
| MySQL unavailable | `503` | Database connection failed |
| Other database operation failure | `500` | Database operation failed |

## Testing the Application

### Manual UI test

1. Open http://127.0.0.1:8000/.
2. Add a user.
3. Confirm that the new row appears.
4. Edit the user and enter a new password.
5. Refresh the page.
6. Delete the user and confirm the row disappears.

### Manual API test

1. Open http://127.0.0.1:8000/docs.
2. Expand `POST /api/users`.
3. Select **Try it out**.
4. Provide valid JSON.
5. Execute the request.
6. Test duplicate email, invalid password, and missing user cases.

This repository does not include an automated test suite. Example pytest or unittest coverage can be added for Pydantic validation, password hashing, database operations, and HTTP endpoints.

## Troubleshooting

### `Could not connect to MySQL`

- Confirm MySQL is running.
- Confirm `schema.sql` was executed.
- Verify `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, and `DB_NAME`.
- Confirm the MySQL user can connect to the `curd` database.

### `An account with this email already exists`

The email value is unique. Use a new email or update the existing record.

### `No module named fastapi` or `mysql`

Activate the virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Port 8000 is already in use

Start Uvicorn on another port:

```bash
python -m uvicorn main:app --reload --port 8001
```

### PowerShell blocks virtual environment activation

You may allow locally created scripts for the current user:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Afterward, activate the environment again.

### The page loads but data does not

- Open http://127.0.0.1:8000/docs and test `GET /api/users`.
- Check browser developer tools for failed requests.
- Check terminal output for database errors.

## Security Notes

The project demonstrates basic password hashing and input validation, but it is not production-ready authentication. Before deploying it:

- Add authentication and authorization
- Add CORS rules only for trusted frontend origins
- Use HTTPS
- Do not expose real database credentials in source control
- Prefer a managed secrets store or environment-specific secret configuration
- Verify passwords with a constant-time password verification function
- Add account-specific authorization and rate limiting
- Use migrations or an ORM such as SQLAlchemy for a larger schema
- Add logging and automated tests

## Interview Preparation

- [Project-specific interview questions](PROJECT_INTERVIEW_QA.md)
- [Python full-stack interview questions](PYTHON_FULLSTACK_INTERVIEW_QA.md)
