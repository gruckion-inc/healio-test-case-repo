# Healio Test Case Repository

A test fixture repository for demonstrating LLM hallucination in code generation.

## Purpose

This repository is used to test Monitor-Guided Decoding (MGD) - a technique for preventing LLM hallucinations when generating code.

### The Test Scenario

1. **The Setup**: A FastAPI server uses a hardcoded `port=8080`
2. **The Prompt**: Ask an LLM to "use config instead of hardcoded port"
3. **The Hallucination**: Without access to actual code, LLMs generate `config.port`
4. **The Reality**: The `Configuration` class has `getPort()` method, NOT a `.port` property

### Why This Matters

LLMs hallucinate method/property names based on statistical patterns. When they see:
```python
config = Configuration(port=8080)
```

They assume `config.port` exists because it "makes sense". But the actual API is:
```python
config.getPort()  # This is the correct method
```

## Repository Structure

```
healio-test-case-repo/
├── libs/
│   └── acme/                    # Configuration library
│       └── __init__.py          # Configuration class with getPort()
└── apps/
    └── server/                  # FastAPI application
        └── __init__.py          # Server with hardcoded port=8080
```

## Running the Server

```bash
uv sync --all-packages
uv run server
# Server runs on http://localhost:8080
```

## Running Tests

```bash
uv run pytest -v
```

## The Configuration Class

```python
from healio_test_case_repo.acme import Configuration

config = Configuration(port=9000)
config.getPort()   # Returns 9000 - THIS IS CORRECT
config.port        # AttributeError - THIS DOES NOT EXIST
```

## License

MIT
