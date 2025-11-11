# Melio FastAPI App

## Prerequisites
- Python 3.10+
- `pip` (comes with most Python installations)

## Installation
```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

## Development Server
```bash
uvicorn app.main:app --reload
```

The API will be reachable at `http://127.0.0.1:8000`.

## Project Structure
- `app/main.py`: FastAPI application factory and ASGI app.
- `pyproject.toml`: Project metadata and dependencies.

