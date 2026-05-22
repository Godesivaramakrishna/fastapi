# FastAPI User Authentication API

A lightweight FastAPI project that demonstrates user registration and login with SQLite persistence, SQLModel ORM models, Pydantic validation, password hashing, and JWT helper utilities. The repository also includes smaller FastAPI practice modules for CRUD-style in-memory users, nested route handling, product filtering, and email OTP verification.

## Features

- User registration with name, phone, email, and password validation
- SQLite database persistence through SQLModel and SQLAlchemy
- Password hashing with Passlib bcrypt
- Login validation using stored hashed passwords
- JWT token creation and verification helper functions
- FastAPI automatic Swagger/OpenAPI documentation
- Demo modules for basic routes, query filtering, and CRUD operations
- Standalone OTP email verification script

## Tech Stack

| Area | Technology |
| --- | --- |
| API framework | FastAPI |
| ASGI server | Uvicorn |
| Data validation | Pydantic, SQLModel |
| ORM/database layer | SQLModel, SQLAlchemy |
| Database | SQLite |
| Authentication utilities | Passlib, python-jose |
| Testing utility | FastAPI TestClient |

## Architecture

```mermaid
flowchart TD
    Client[API Client / Browser / Postman] --> Docs[FastAPI OpenAPI Docs]
    Client --> Routes[FastAPI Routes in main.py]

    Routes --> Register[/POST /register/]
    Routes --> Login[/POST /login/]
    Routes --> AuthHelpers[Password and JWT Helpers]

    Register --> Validation[CreateUser Schema]
    Login --> LoginSchema[loginUser Schema]
    Validation --> UserModel[User SQLModel]
    LoginSchema --> QueryUser[Query User by Email]

    AuthHelpers --> Bcrypt[Passlib bcrypt hashing]
    AuthHelpers --> JWT[python-jose JWT encode/decode]

    UserModel --> Session[SQLModel Session Dependency]
    QueryUser --> Session
    Session --> SQLite[(users.db SQLite Database)]

    subgraph Practice Modules
        DemoMain[fastapi/main.py]
        DemoCrud[fastapi/pmodel.py]
        ProductSearch[fastapi/search.py]
        OTP[otp_validator.py]
    end
```

## Project Structure

```text
.
|-- main.py                # Main FastAPI app with register/login and auth helpers
|-- models.py              # SQLModel table and request schemas
|-- otp_validator.py       # Standalone Gmail OTP verification script
|-- test_debug.py          # Simple TestClient script for /register
|-- users.db               # Local SQLite database
|-- uploads/               # Uploaded files used by earlier upload experiments
`-- fastapi/
    |-- main.py            # Basic FastAPI route and nested order demo
    |-- pmodel.py          # In-memory user CRUD demo
    `-- search.py          # Product filtering demo with query parameters
```

## Main Application Flow

1. FastAPI starts from `main.py`.
2. The lifespan function creates database tables using `SQLModel.metadata.create_all(engine)`.
3. `/register` validates the request body with `CreateUser`.
4. The password is hashed with bcrypt before saving the user.
5. User data is persisted to `users.db`.
6. `/login` checks the email, verifies the password, and returns the matched user record.

## API Endpoints

### Register User

```http
POST /register
Content-Type: application/json
```

Request body:

```json
{
  "name": "Test User",
  "email": "test@example.com",
  "phone": 1234567890,
  "password": "testpassword123"
}
```

Behavior:

- Rejects duplicate email addresses
- Hashes the password before storage
- Stores user details in SQLite
- Returns the created user record

### Login User

```http
POST /login
Content-Type: application/json
```

Request body:

```json
{
  "email": "test@example.com",
  "password": "testpassword123"
}
```

Behavior:

- Looks up the user by email
- Verifies the provided password against the stored bcrypt hash
- Returns the user record when credentials are valid

## Data Models

### User Table

| Field | Type | Notes |
| --- | --- | --- |
| `id` | Integer | Primary key |
| `name` | String | Indexed |
| `phone` | Integer | Must be a 10-digit number |
| `email` | Email string | Unique and indexed |
| `hashed_password` | String | Stored bcrypt hash |

### Request Schemas

| Schema | Purpose |
| --- | --- |
| `CreateUser` | Validates registration data |
| `loginUser` | Validates login data |

## Setup

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

This repository currently does not include a `requirements.txt` file. Install the required packages manually:

```bash
pip install fastapi uvicorn sqlmodel "passlib[bcrypt]" python-jose email-validator
```

If you are using the existing `.venv` environment in this repository, these packages are already present:

```text
fastapi
uvicorn
sqlmodel
sqlalchemy
pydantic
passlib
python-jose
email-validator
```

### 3. Run the main API

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Alternative OpenAPI documentation:

```text
http://127.0.0.1:8000/redoc
```

## Run the Debug Test

```bash
python test_debug.py
```

This script sends a sample request to the `/register` endpoint using FastAPI `TestClient`.

## Demo Modules

The `fastapi/` folder contains separate learning examples:

| File | Description | Example command |
| --- | --- | --- |
| `fastapi/main.py` | Basic routes and nested user order lookup | `uvicorn fastapi.main:app --reload` |
| `fastapi/pmodel.py` | In-memory user CRUD API | `uvicorn fastapi.pmodel:app --reload` |
| `fastapi/search.py` | Product filtering by category and max price | `uvicorn fastapi.search:app --reload` |

## Security Notes

- `SECRET_KEY` is currently hardcoded in `main.py`. Move it to an environment variable before production use.
- `otp_validator.py` contains a hardcoded Gmail address and app password. This should be removed from source code and replaced with environment variables.
- The `/login` endpoint currently returns the user record. The JWT helper functions exist, but the endpoint does not yet return an access token.
- `users.db`, local virtual environments, uploaded files, and cache folders should normally be excluded from version control in production projects.

## Recommended Next Improvements

- Add `requirements.txt` or `pyproject.toml`
- Add a `.gitignore`
- Update `/login` to return a JWT access token
- Add protected routes using `current_user`
- Move secrets and database configuration into environment variables
- Add automated tests for registration, login, duplicate emails, and invalid credentials
- Add database migrations if the schema grows

## License

No license file is currently included in this repository.
