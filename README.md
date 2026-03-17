# Book Manager API

A Python backend project implementing authentication and authorization for managing books.

## Features
- **Authentication**: JWT-based login and user registration.
- **Authorization (RBAC)**:
    - `admin`: Can Add, Edit, Delete, and Read books.
    - `user`: Can only Read books.
- **Swagger Documentation**: Interactive API documentation at `/docs`.
- **Database**: SQLite with SQLAlchemy.
- **Tests**: Comprehensive tests using `pytest` for authentication and role-based access control.

## Project Structure
- `app/`: Source code.
  - `main.py`: Entry point and FastAPI setup.
  - `auth.py`: JWT and security logic.
  - `routers/`: API endpoints for authentication and books.
  - `models.py`: Database models.
  - `schemas.py`: Pydantic validation schemas.
- `tests/`: Automated tests.

## Setup and Running

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Review configuration**:
   Update `config.yml` to change database settings, JWT settings, API metadata, and seed data.

3. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

4. **Access Documentation**:
   - Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - Redoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Mock Data
On startup, the system seeds:
- Users:
    - `admin` (password: `password`, role: `admin`)
    - `user` (password: `password`, role: `user`)
- Books: A collection of classic books.

## Testing
Run tests with:
```bash
PYTHONPATH=. pytest tests/
```
