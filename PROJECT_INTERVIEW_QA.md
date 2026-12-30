# Project Interview Questions and Answers

This guide covers questions about this FastAPI, JavaScript, HTML, CSS, and MySQL CRUD project.

## 1. Explain this project in one minute.

This is a single-page user management application. The HTML and CSS provide the interface, JavaScript uses the Fetch API to call a FastAPI REST API, and FastAPI stores user records in MySQL. The project supports create, read, update, and delete operations. It validates input with Pydantic, hashes passwords with PBKDF2-SHA256, uses a unique database constraint for email addresses, and returns appropriate HTTP status codes.

## 2. What is CRUD?

CRUD means:

- Create: insert a new record
- Read: retrieve one or multiple records
- Update: modify an existing record
- Delete: remove a record

In this project, the REST mappings are `POST`, `GET`, `PUT`, and `DELETE`.

## 3. Which files perform which responsibilities?

- `main.py`: FastAPI application, Pydantic models, database connections, password hashing, and API routes
- `schema.sql`: database and table definition
- `static/index.html`: UI structure
- `static/app.js`: API calls and browser event handling
- `static/styles.css`: layout and responsive design
- `requirements.txt`: Python dependencies

## 4. How does the frontend communicate with the backend?

The frontend calls relative URLs such as `/api/users` using `fetch()`. The JavaScript sets `Content-Type: application/json`, sends JSON for POST and PUT requests, and parses the JSON response.

```javascript
const response = await fetch("/api/users", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    firstname: "Aarav",
    lastname: "Patil",
    emailid: "aarav@example.com",
    password: "StrongPass123"
  })
});
```

## 5. What does FastAPI do here?

FastAPI registers HTTP routes and automatically generates OpenAPI documentation. It uses Pydantic to parse and validate request bodies and uses Python type hints for endpoint parameters.

```python
@app.post("/api/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserInput):
    ...
```

## 6. Why is Pydantic used?

Pydantic validates field lengths and types before the endpoint performs database work. Custom validators trim names and normalize or validate email addresses.

```python
@field_validator("emailid")
@classmethod
def email_must_be_valid(cls, value: str) -> str:
    value = value.strip().lower()
    if not EMAIL_PATTERN.fullmatch(value):
        raise ValueError("Enter a valid email address")
    return value
```

## 7. How is MySQL connected?

The `get_connection()` function reads database configuration from environment variables and returns a `mysql.connector` connection. It converts connection errors into FastAPI `503 Service Unavailable` responses.

```python
def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "curd"),
    )
```

## 8. Why are SQL parameter placeholders used?

Parameters such as `%s` prevent submitted values from being interpreted as SQL code. They also keep SQL structure separate from user-provided data.

```python
cursor.execute(
    "INSERT INTO users (firstname, lastname, emailid, password) "
    "VALUES (%s, %s, %s, %s)",
    (user.firstname, user.lastname, user.emailid, hash_password(user.password)),
)
```

This is generally safer than concatenating input into a SQL string.

## 9. Why is the password not stored directly?

Plain-text passwords expose every account if database data is stolen. The project creates a random salt and derives a hash using PBKDF2-HMAC-SHA256. The salt prevents identical passwords from producing the same stored hash.

The project does not currently return password values from any API response.

## 10. Explain the password storage format.

The format is:

```text
pbkdf2_sha256$310000$random_salt_hex$password_hash_hex
```

It contains the algorithm, iteration count, salt, and derived hash. Including the algorithm and iteration count in the string makes future verification or migration easier.

## 11. Why does the API exclude passwords from list results?

`public_user()` explicitly returns only `id`, `firstname`, `lastname`, and `emailid`. The SQL query does not select password data either. This implements least-privilege response design and prevents accidental disclosure.

```python
def public_user(row: dict) -> dict:
    return {
        "id": row["id"],
        "firstname": row["firstname"],
        "lastname": row["lastname"],
        "emailid": row["emailid"],
    }
```

## 12. How is duplicate email handled?

The `users.emailid` column has a unique constraint named `uq_users_emailid`. If MySQL returns error number `1062`, the backend converts it to HTTP `409 Conflict` with a readable message.

## 13. How are update operations implemented?

`PUT /api/users/{user_id}` validates the complete request body, hashes the new password, and updates all editable fields. If no row is affected, it checks whether the ID exists and returns `404` for an unknown user.

## 14. Can a user be edited without changing the password?

The current frontend and backend require a password for both create and update operations. When editing, the UI tells the user to enter a new password. This is a limitation that could be improved with a separate optional password field or a dedicated password-change endpoint.

## 15. How are database transactions used?

MySQL writes call `connection.commit()` after success and `connection.rollback()` after a database error. Commit makes the change permanent. Rollback prevents a partially successful write from remaining.

```python
cursor.execute(...)
connection.commit()
```

## 16. What happens if MySQL is unavailable?

`get_connection()` catches `mysql.connector.Error` and raises HTTP `503 Service Unavailable`. The frontend receives the detail and displays it through `showStatus(..., true)`.

## 17. What HTTP status codes does the project use?

- `201`: user created
- `200`: successful read, update, or delete
- `404`: requested user does not exist
- `409`: duplicate email
- `422`: Pydantic validation failure
- `500`: unexpected database operation failure
- `503`: database connection failure

## 18. What is the difference between `PUT` and `PATCH`?

`PUT` is normally used for a full replacement and `PATCH` for partial changes. This project uses `PUT` and requires the full user body. A future implementation could use `PATCH` and optional fields for partial updates.

## 19. Why is Uvicorn used?

Uvicorn is an ASGI server that runs the FastAPI application. FastAPI defines the application and routes; Uvicorn serves them over HTTP.

## 20. How does static file serving work?

FastAPI mounts the `static` directory at `/static`:

```python
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
```

The root route returns `static/index.html`. The HTML then references `/static/styles.css` and `/static/app.js`.

## 21. Why use `BASE_DIR`?

`BASE_DIR = Path(__file__).resolve().parent` identifies the project directory independent of the terminal working directory. It helps FastAPI locate the static files reliably.

## 22. How does the frontend handle validation errors?

The API response may contain a `detail` array for Pydantic validation errors. JavaScript maps the array messages into one readable string and displays it in the status area.

## 23. How is XSS reduced in the rendered table?

The frontend assigns names and emails using `textContent`, not raw HTML. That prevents user values from being interpreted as HTML or JavaScript.

## 24. What improvement would you make first for production?

A good answer can include authentication, authorization, password verification, migrations, ORM usage, automated tests, HTTPS, secrets management, structured logging, and request-level database sessions.

## 25. How would you add authentication?

Possible implementation:

1. Add an auth users table or role field.
2. Hash passwords and verify them using a secure password library.
3. Issue JWT or session credentials after login.
4. Protect mutation endpoints with dependency injection.
5. Add logout, password change, and authorization checks.

## 26. How would you implement pagination?

FastAPI can accept `skip` and `limit` query parameters. The SQL query would use `LIMIT` and `OFFSET`, and SQLAlchemy or a count query could provide the total count:

```python
@app.get("/api/users")
def list_users(skip: int = 0, limit: int = 100):
    cursor.execute(
        "SELECT id, firstname, lastname, emailid "
        "FROM users ORDER BY id DESC LIMIT %s OFFSET %s",
        (limit, skip),
    )
```

## 27. How would you write tests for this project?

Use FastAPI's `TestClient` or an async HTTP client and a test MySQL database. Test:

- successful create, read, update, and delete
- blank names
- invalid email
- short password
- duplicate email
- unknown user ID
- database connection failure
- password hash format
- password exclusion from API responses
