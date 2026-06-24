# 🔐 Token Generator API

A lightweight Python web application built with **FastAPI** that exposes HTTP endpoints for generating pseudo-random tokens and SHA-256 checksums from text.

> **ABC Project · Built by Mr. Mark · Assisted by GitHub Copilot**

---

## 📋 Features

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Interactive HTML form (welcome page) |
| `/token` | GET | Generate a 32-char random alphanumeric token |
| `/tokenize` | POST | Compute SHA-256 checksum of input text |
| `/docs` | GET | Auto-generated Swagger UI (FastAPI built-in) |
| `/redoc` | GET | ReDoc API documentation |

---

## 🗂️ Project Structure

```
.
├── main.py          # FastAPI application — all routes & logic
├── test_main.py     # Pytest test suite (11 test cases)
└── README.md        # This file
```

---

## ⚙️ Prerequisites

- Python 3.8+
- pip

---

## 🚀 Running the App with Uvicorn

### 1. Install dependencies

```bash
pip install fastapi uvicorn pydantic
```

### 2. Start the development server

```bash
uvicorn main:app --reload
```

- `main` → the Python file (`main.py`)
- `app` → the FastAPI instance inside it
- `--reload` → auto-restarts on code changes (development only)

The server starts at **http://127.0.0.1:8000** by default.

### 3. Custom host / port

```bash
# Listen on all interfaces, port 8080
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

---

## 🌐 Using the API

### Generate a random token

```bash
curl http://127.0.0.1:8000/token
```

**Response:**
```json
{ "token": "aB3xZ9qRmK2pLwNvYcEjHtFsDuOiGb7e" }
```

---

### Compute a text checksum

```bash
curl -X POST http://127.0.0.1:8000/tokenize \
     -H "Content-Type: application/json" \
     -d '{"text": "Hello, World!"}'
```

**Response:**
```json
{
  "text": "Hello, World!",
  "checksum": "dffd6021bb2bd5b0af676290809ec3a53f8a99021a6f8820891c49e7f3f7a1e",
  "token": "kX7mN2..."
}
```

---

## 🧪 Running Tests

```bash
pip install httpx pytest
pytest test_main.py -v
```

Expected output — all 15 tests passing:

```
tests/test_main.py::TestGenerateFunction::test_default_length        PASSED
tests/test_main.py::TestGenerateFunction::test_custom_length          PASSED
...
15 passed in 0.45s
```

---

## 📖 Interactive API Docs

After starting the server, open your browser at:

- **Swagger UI** → http://127.0.0.1:8000/docs
- **ReDoc** → http://127.0.0.1:8000/redoc

---

## 🤖 About GitHub Copilot in this project

This application was developed with **GitHub Copilot** as an AI pair programmer. Copilot assisted with:

- Generating the `TextInput` Pydantic model
- Suggesting the `/tokenize` POST endpoint logic
- Writing docstrings and inline comments
- Creating the complete test suite in `test_main.py`
- Designing the HTML welcome page layout

---

## 📜 License

MIT — free to use and modify.
