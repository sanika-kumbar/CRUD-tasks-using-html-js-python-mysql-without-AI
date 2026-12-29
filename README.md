# Users CRUD with FastAPI, HTML, JavaScript, and MySQL

A single-page user manager backed by a small FastAPI REST API. The page supports creating, listing, updating, and deleting users without navigating away.

## Requirements

- Python 3.10 or later
- MySQL Server 8.0 or later
- A MySQL account allowed to create/use the `curd` database and its `users` table

The database name is `curd`. The table has the requested `firstname`, `lastname`, `emailid`, and `password` columns, plus an auto-incrementing `id` primary key so each record can be updated and deleted.

## 1. Create the database and table

From the project directory, run the schema file with a MySQL account that can create databases:

```bash
mysql -u root -p < schema.sql
```

Or paste `schema.sql` into the MySQL client. The SQL is intentionally kept in one small file and can safely be run again.

## 2. Configure MySQL connection settings

The app reads these environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `DB_HOST` | `localhost` | MySQL server host |
| `DB_PORT` | `3306` | MySQL server port |
| `DB_USER` | `root` | MySQL username |
| `DB_PASSWORD` | empty | MySQL password |
| `DB_NAME` | `curd` | Database name |

Set them in your terminal before starting the app. For example, in PowerShell:

```powershell
$env:DB_HOST = "localhost"
$env:DB_PORT = "3306"
$env:DB_USER = "root"
$env:DB_PASSWORD = "your_mysql_password"
$env:DB_NAME = "curd"
```

In Command Prompt:

```bat
set DB_HOST=localhost
set DB_PORT=3306
set DB_USER=root
set DB_PASSWORD=your_mysql_password
set DB_NAME=curd
```

Use the same terminal for the next steps so the settings remain available. `.env.example` lists the settings; the application does not load a `.env` file automatically.

## 3. Install and run

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

PowerShell activation:

```powershell
.\.venv\Scripts\Activate.ps1
```

Command Prompt activation:

```bat
.venv\Scripts\activate
```

Install and start FastAPI:

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open **http://127.0.0.1:8000/** for the single-page user manager. The interactive API reference is at **http://127.0.0.1:8000/docs**.

## REST endpoints

| Method | URL | Operation |
| --- | --- | --- |
| `GET` | `/api/users` | List users |
| `POST` | `/api/users` | Create a user |
| `PUT` | `/api/users/{id}` | Update a user |
| `DELETE` | `/api/users/{id}` | Delete a user |

Create and update requests use JSON with `firstname`, `lastname`, `emailid`, and `password`. Passwords must be at least 8 characters. Email addresses must be unique. For security, passwords are salted and hashed before they are stored; API responses and the user list never return password values. When editing in the page, enter a new password to replace the stored hash.

## Troubleshooting

- If the page loads but users do not, check that MySQL is running, `schema.sql` was applied, and the `DB_*` settings match your MySQL account.
- If another process uses port `8000`, start the app on another port, for example `python -m uvicorn main:app --reload --port 8001`, then open `http://127.0.0.1:8001/`.
- Validation errors and duplicate email addresses are reported by the API and shown in the page.
