# Python Full-Stack Interview Questions and Answers

This guide contains commonly asked Python full-stack questions and concise answers suitable for interviews.

## 1. What is Python full-stack development?

It means developing both server-side and browser-side parts of an application. A Python backend handles HTTP requests, validation, business logic, and database access. Frontend technologies provide the interface. Common stacks include FastAPI or Django with HTML, CSS, JavaScript, and MySQL/PostgreSQL.

## 2. What is the difference between FastAPI and Django?

FastAPI is a lightweight, async-friendly API framework based on ASGI and Pydantic. Django is a larger full-stack framework with built-in ORM, admin, authentication, templates, migrations, and many conventions.

Use FastAPI for fast REST services and modern async APIs. Use Django for applications that benefit from its complete ecosystem and conventions.

## 3. What is ASGI?

ASGI is an asynchronous server interface for Python web applications. It supports HTTP and WebSockets and allows concurrent operations. Uvicorn is an ASGI server. WSGI is a synchronous interface used by older applications and servers.

## 4. What is the difference between Uvicorn and FastAPI?

FastAPI creates the application, routes, models, and API behavior. Uvicorn is the server process that receives network requests and forwards them to the ASGI application.

## 5. What are Pydantic models used for?

Pydantic validates and converts request data according to Python types and constraints. It can also serialize response data and generate API schema.

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=0)
```

## 6. What are type hints?

Type hints document the expected types of variables and function parameters:

```python
def add(a: int, b: int) -> int:
    return a + b
```

They help editors and static analyzers, but Python normally does not enforce them at runtime.

## 7. What is dependency injection in FastAPI?

Dependency injection provides reusable shared resources or logic to routes. Examples include database sessions, authenticated users, and configuration:

```python
from fastapi import Depends

def get_db():
    db = create_connection()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def users(db=Depends(get_db)):
    ...
```

## 8. What is an ORM?

An ORM, or Object Relational Mapper, maps Python objects to database tables and records. SQLAlchemy is a common Python ORM. Benefits include schema abstractions and migrations. Raw SQL may be simpler for small projects and gives finer control.

## 9. What is SQLAlchemy?

SQLAlchemy is a Python database toolkit and ORM. It provides a SQL expression interface, engine management, models, sessions, and relationship mapping. With FastAPI it is commonly used to manage PostgreSQL or MySQL connections.

## 10. What is the difference between synchronous and asynchronous code?

Synchronous code waits for an operation to finish before continuing. Asynchronous code suspends a task during I/O and lets the event loop run other tasks. Use `async def` and async database or HTTP libraries for I/O-heavy async applications.

```python
async def get_data():
    response = await client.get("/api/items")
    return response.json()
```

Do not block an async loop with CPU-heavy work or blocking I/O.

## 11. What is REST?

REST is an architectural style for HTTP-based APIs. It commonly maps resources to endpoints and uses standard methods:

| Method | Meaning |
| --- | --- |
| GET | Retrieve |
| POST | Create |
| PUT | Replace |
| PATCH | Update partially |
| DELETE | Remove |

## 12. What is JSON?

JSON is a text format for structured data. It uses objects, arrays, strings, numbers, booleans, and `null`. Frontends and REST APIs commonly exchange JSON.

```json
{"id": 1, "name": "Aarav", "active": true}
```

## 13. What are HTTP status codes?

Examples:

- `200 OK`: request succeeded
- `201 Created`: resource created
- `400 Bad Request`: malformed or invalid request
- `401 Unauthorized`: authentication required
- `403 Forbidden`: authenticated user lacks permission
- `404 Not Found`: resource absent
- `409 Conflict`: state conflict
- `422 Unprocessable Entity`: semantically invalid data
- `500 Internal Server Error`: server failure

## 14. What is CORS?

CORS is browser security that restricts frontend JavaScript from requesting resources from another origin. Configure trusted origins on the backend. It is not a substitute for authentication or authorization.

## 15. What is authentication?

Authentication verifies identity. For example, a user supplies credentials and receives a session or token.

## 16. What is authorization?

Authorization determines what an authenticated identity may do. For example, a normal user may view records, while an administrator may delete them.

## 17. Session authentication versus JWT?

Session authentication stores server-side session state and sends a session cookie. JWT authentication sends a signed token containing claims. Sessions are often easier to revoke. JWTs may scale across services but require careful storage, expiry, refresh, and revocation design.

## 18. Why should passwords be hashed?

Hashes limit the value of stolen password data. Passwords should be hashed using modern purpose-built password algorithms such as Argon2 or bcrypt and never encrypted with a reversible key. Add a unique salt.

## 19. What is SQL injection?

SQL injection occurs when untrusted input changes SQL query structure. Use parameterized queries or ORM APIs:

```python
cursor.execute(
    "SELECT * FROM users WHERE emailid = %s",
    (email,),
)
```

Never concatenate request values into SQL strings.

## 20. What are database transactions?

A transaction groups database operations into an atomic unit. `COMMIT` persists all operations. `ROLLBACK` cancels them. This maintains consistency when several writes must succeed together.

## 21. What is the difference between `WHERE` and `HAVING`?

`WHERE` filters rows before grouping. `HAVING` filters aggregate results after grouping.

```sql
SELECT department, COUNT(*)
FROM employees
WHERE active = 1
GROUP BY department
HAVING COUNT(*) > 5;
```

## 22. What is indexing?

An index improves lookup and sorting speed for selected columns. It adds write and storage costs. Use indexes for common filters, joins, and unique constraints. Add composite indexes according to query patterns.

## 23. What is database normalization?

Normalization organizes tables to reduce duplicate data and update anomalies. For example, store user details once instead of repeating them in every order. Denormalization may improve read performance but requires careful consistency control.

## 24. What is migration?

A migration is a versioned database schema change. Tools such as Alembic track changes and can upgrade or downgrade schemas. It helps teams keep development, testing, and production schemas consistent.

## 25. What is virtual environment isolation?

A virtual environment contains project-specific Python packages. It prevents dependencies and versions from conflicting with the system Python or other projects.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 26. What is a generator?

A generator yields values lazily, one at a time:

```python
def count_up(limit):
    for number in range(limit):
        yield number

for number in count_up(3):
    print(number)
```

It is memory-efficient for large sequences and supports iterators.

## 27. What is a decorator?

A decorator wraps a function to add behavior:

```python
def log_call(func):
    def wrapper(*args, **kwargs):
        print("Calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@log_call
def greet(name):
    return f"Hello, {name}"
```

FastAPI routes and framework middleware use decorators and decorator-like patterns.

## 28. What are `*args` and `**kwargs`?

`*args` accepts positional arguments as a tuple. `**kwargs` accepts keyword arguments as a dictionary.

```python
def example(*args, **kwargs):
    print(args)
    print(kwargs)

example(1, 2, mode="fast")
```

## 29. What is a list, tuple, set, and dictionary?

- List: ordered, mutable, duplicate values allowed
- Tuple: ordered, immutable
- Set: unordered collection of unique values
- Dictionary: key-value mapping

```python
values = [1, 2, 2]
coordinates = (10, 20)
unique = {1, 2, 3}
user = {"name": "Aarav", "age": 25}
```

## 30. What is the difference between `==` and `is`?

`==` compares values. `is` compares object identity:

```python
left = [1, 2]
right = [1, 2]
print(left == right)  # True
print(left is right)  # False
```

Use `is` mainly for object identity and singletons such as `None`.

## 31. What are exceptions?

Exceptions represent runtime errors. Catch only the exceptions you can meaningfully handle:

```python
try:
    result = 10 / number
except ZeroDivisionError:
    result = None
finally:
    print("Calculation complete")
```

Avoid broad `except Exception` blocks unless logging or cleanup requires them.

## 32. What are context managers?

Context managers perform setup and cleanup:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    contents = file.read()
```

The `finally` behavior in file context management closes the file even if reading fails.

## 33. What is garbage collection?

Python uses automatic memory management and reference counting. It also has a cyclic garbage collector for objects that reference each other. Developers usually do not call it manually.

## 34. What is unit testing?

Unit testing verifies a small isolated behavior. Python tools include `unittest` and `pytest`.

```python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

## 35. What is mocking?

Mocking replaces external dependencies while testing. For example, mock a database connection so route logic can be tested without a real database.

## 36. What is caching?

Caching stores computed or database results for reuse. It reduces latency and load but must use sensible invalidation and TTL values. Examples include Redis and in-memory application caches.

## 37. What is pagination?

Pagination divides a large list into pages using parameters such as `skip` and `limit` or cursor values. Cursor pagination is better for frequently changing datasets.

## 38. What is idempotency?

An operation is idempotent if repeated executions have the same resulting state. Updating or deleting the same known resource is generally idempotent. Creating a record repeatedly may create duplicates unless the request has an idempotency key or unique constraint.

## 39. What is the difference between stateful and stateless APIs?

A stateless API does not require server memory to understand later requests. A session-based API is stateful from the server's perspective because it uses session state. JWT APIs can be stateless if authorization data is validated without server session lookup.

## 40. What is middleware?

Middleware processes requests before routes and/or responses afterward. Use it for logging, request IDs, compression, CORS, security headers, and timing.

## 41. How would you deploy a FastAPI application?

Typical steps:

1. Add environment-based configuration.
2. Install dependencies in a virtual environment or container.
3. Run migrations.
4. Start Uvicorn with a process manager or use Gunicorn with Uvicorn workers.
5. Place a reverse proxy such as Nginx in front.
6. Configure HTTPS, secrets, health checks, logging, and monitoring.

## 42. What is Docker?

Docker packages application code, dependencies, runtime configuration, and OS-level files into a container image. It provides repeatable environments across development and deployment. Containers should be isolated and use environment variables or secret stores for credentials.

## 43. What are environment variables?

Environment variables are process-level configuration values, commonly used for database hosts, credentials, and feature settings:

```python
import os

database_url = os.getenv("DATABASE_URL")
```

Do not commit production credentials or secrets.

## 44. What is logging?

Logging records application events for debugging and monitoring. Use log levels, structured fields, request IDs, and secret-safe formatting. Avoid logging raw passwords or database credentials.

## 45. What should be included in a full-stack interview project explanation?

Use this structure:

1. Problem and users
2. Architecture and technology choices
3. Request flow
4. Database design
5. Validation and security
6. Challenges and trade-offs
7. Tests
8. Deployment
9. Future improvements
