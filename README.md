# mcp-agent-workspace

MCP stdio server exposing safe arithmetic and text tools, plus an HTTP workspace with optional OpenAI tool selection.

## Quick start

Python 3.11+.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://localhost:8000/docs for the interactive API. POST /execute {"name":"add","arguments":{"a":2,"b":3}}. Run python app.py for MCP stdio transport.

Run tests with `python -m pytest -q`. Optional OpenAI credentials are supplied through environment variables, never committed.

## Architecture

Client → FastAPI → project-specific processing → JSON response.

## Scope

Portfolio prototype using synthetic data. No production performance claims. Authentication, deployment hardening and load testing are future work.
