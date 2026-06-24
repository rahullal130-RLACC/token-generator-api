"""
main.py - FastAPI Token Generator Application
=============================================
A Python web app that serves an HTTP API for generating
pseudo-random tokens and checksums from text input.

Author  : Mr. Mark (Fresher, ABC Project)
Manager : Mr. John
"""

import hashlib
import secrets
import string
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# ---------------------------------------------------------------------------
# FastAPI app instance
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Token Generator API",
    description="Generate pseudo-random tokens and text checksums via HTTP.",
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# Pydantic model for the /tokenize endpoint
# Accepts a JSON body with a single "text" field.
# ---------------------------------------------------------------------------
class TextInput(BaseModel):
    """Request body for the /tokenize endpoint."""
    text: str


# ---------------------------------------------------------------------------
# Helper: generate a pseudo-random token
# ---------------------------------------------------------------------------
def generate(length: int = 32) -> str:
    """
    Generate a pseudo-random alphanumeric token.

    Args:
        length (int): Number of characters in the token. Defaults to 32.

    Returns:
        str: A URL-safe random token string.
    """
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


# ---------------------------------------------------------------------------
# Endpoint 1: GET / — Welcome page (HTML form)
# ---------------------------------------------------------------------------
@app.get("/", response_class=HTMLResponse, summary="Welcome page with HTML form")
async def root():
    """
    Serves an interactive HTML form so users can:
    - Generate a random token with one click.
    - Submit text and receive its SHA-256 checksum.

    Returns:
        HTMLResponse: A styled HTML page with two forms.
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <title>Token Generator — ABC Project</title>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }
            .container {
                background: rgba(255,255,255,0.05);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255,255,255,0.1);
                border-radius: 16px;
                padding: 40px;
                max-width: 600px;
                width: 100%;
                box-shadow: 0 20px 60px rgba(0,0,0,0.4);
            }
            h1 {
                color: #e94560;
                font-size: 1.8rem;
                margin-bottom: 6px;
            }
            .subtitle {
                color: #a0aec0;
                font-size: 0.9rem;
                margin-bottom: 30px;
            }
            .welcome-banner {
                background: linear-gradient(90deg, #e94560, #0f3460);
                border-radius: 10px;
                padding: 14px 20px;
                color: white;
                font-size: 1rem;
                margin-bottom: 28px;
                display: flex;
                align-items: center;
                gap: 10px;
            }
            .card {
                background: rgba(255,255,255,0.07);
                border-radius: 12px;
                padding: 24px;
                margin-bottom: 20px;
                border: 1px solid rgba(255,255,255,0.08);
            }
            .card h2 {
                color: #63b3ed;
                font-size: 1rem;
                margin-bottom: 16px;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            input[type="text"] {
                width: 100%;
                padding: 12px 16px;
                border-radius: 8px;
                border: 1px solid rgba(255,255,255,0.2);
                background: rgba(255,255,255,0.08);
                color: white;
                font-size: 1rem;
                margin-bottom: 14px;
                outline: none;
                transition: border 0.2s;
            }
            input[type="text"]:focus {
                border-color: #e94560;
            }
            button {
                width: 100%;
                padding: 12px;
                border: none;
                border-radius: 8px;
                background: linear-gradient(90deg, #e94560, #c62a47);
                color: white;
                font-size: 1rem;
                cursor: pointer;
                transition: opacity 0.2s;
            }
            button:hover { opacity: 0.88; }
            .result {
                margin-top: 14px;
                padding: 12px 16px;
                background: rgba(0,0,0,0.3);
                border-radius: 8px;
                color: #68d391;
                font-family: monospace;
                font-size: 0.92rem;
                word-break: break-all;
                display: none;
            }
            .footer {
                text-align: center;
                color: #4a5568;
                font-size: 0.8rem;
                margin-top: 20px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔐 Token Generator</h1>
            <p class="subtitle">ABC Project · Python FastAPI App</p>

            <div class="welcome-banner">
                👋 Welcome, <strong>Mark!</strong> &nbsp;Ready to generate some tokens?
            </div>

            <!-- Card 1: Random Token Generator -->
            <div class="card">
                <h2>⚡ Random Token</h2>
                <button onclick="genToken()">Generate Token</button>
                <div class="result" id="tokenResult"></div>
            </div>

            <!-- Card 2: Text Checksum (SHA-256) -->
            <div class="card">
                <h2>🔎 Text Checksum</h2>
                <input type="text" id="textInput" placeholder="Enter text to tokenize…" />
                <button onclick="tokenizeText()">Get Checksum</button>
                <div class="result" id="checksumResult"></div>
            </div>

            <p class="footer">Powered by FastAPI · Built with ❤️ using GitHub Copilot</p>
        </div>

        <script>
            async function genToken() {
                const res = await fetch('/token');
                const data = await res.json();
                const el = document.getElementById('tokenResult');
                el.textContent = '🔑 ' + data.token;
                el.style.display = 'block';
            }

            async function tokenizeText() {
                const text = document.getElementById('textInput').value.trim();
                if (!text) { alert('Please enter some text first.'); return; }
                const res = await fetch('/tokenize', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text })
                });
                const data = await res.json();
                const el = document.getElementById('checksumResult');
                el.textContent = '🔐 SHA-256: ' + data.checksum;
                el.style.display = 'block';
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


# ---------------------------------------------------------------------------
# Endpoint 2: GET /token — Generate a random token
# ---------------------------------------------------------------------------
@app.get("/token", summary="Generate a random token")
async def get_token():
    """
    Generate and return a 32-character pseudo-random alphanumeric token.

    Returns:
        dict: `{ "token": "<random_string>" }`

    Example response:
        ```json
        { "token": "aB3xZ9qR..." }
        ```
    """
    return {"token": generate()}


# ---------------------------------------------------------------------------
# Endpoint 3: POST /tokenize — Accept text, return SHA-256 checksum
# ---------------------------------------------------------------------------
@app.post("/tokenize", summary="Compute SHA-256 checksum of input text")
async def tokenize(body: TextInput):
    """
    Accept a JSON body with a `text` field and return its SHA-256 checksum.

    Args:
        body (TextInput): JSON request body containing `text`.

    Returns:
        dict: `{ "text": "<original>", "checksum": "<sha256_hex>", "token": "<random>" }`

    Example request:
        ```json
        { "text": "Hello, World!" }
        ```

    Example response:
        ```json
        {
            "text": "Hello, World!",
            "checksum": "dffd6021bb2bd5b0af676290809ec3a5...",
            "token": "kX7mN2..."
        }
        ```
    """
    checksum = hashlib.sha256(body.text.encode()).hexdigest()
    return {
        "text": body.text,
        "checksum": checksum,
        "token": generate(),
    }
