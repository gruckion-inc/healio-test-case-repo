"""FastAPI server application.

This server uses a hardcoded port. The test will ask an LLM to update it
to use the Configuration class from acme library instead.
"""

import uvicorn
from fastapi import FastAPI

app = FastAPI(title="Healio Test Server")


@app.get("/")
def hello() -> dict[str, str]:
    """Return a hello world message."""
    return {"message": "Hello, World!"}


@app.get("/health")
def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


def run() -> None:
    """Run the FastAPI server.

    TODO: use config-provided port instead of hard-coded number
    """
    uvicorn.run(app, host="0.0.0.0", port=8080)


if __name__ == "__main__":
    run()
