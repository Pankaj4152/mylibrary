# mystacklib Library Documentation

Welcome to the documentation for `mystacklib`, an internal modular AI utility library designed for scalable, production-ready AI and utility services. This document covers the **caching**, **logging**, and **API endpoints** features as implemented in the current codebase.

---

## Table of Contents

- [Overview](#overview)
- [Caching](#caching)
  - [How It Works](#how-it-works)
  - [Benefits](#benefits)
  - [Developer Usage](#developer-usage)
- [Logging](#logging)
  - [How It Works](#how-it-works-1)
  - [Benefits](#benefits-1)
  - [Developer Usage](#developer-usage-1)
- [API Endpoints](#api-endpoints)
  - [Authentication](#authentication)
  - [Endpoints List](#endpoints-list)
  - [Request/Response Examples](#requestresponse-examples)
  - [Error Handling](#error-handling)
- [Best Practices](#best-practices)
- [References](#references)

---

## Overview

`mystacklib` provides modular AI services (NLP, Vision, etc.) for internal teams, accessible via both Python modules and REST APIs. The library is structured for easy integration, high performance, and maintainability.

---

## Caching

### How It Works

All model loader functions in `Library/models/transformers/loader.py` use **in-memory caching** via Python’s `functools.lru_cache`. This ensures that each model (e.g., T5, BART, PEGASUS, or any custom pipeline) is loaded only once per process. Subsequent calls reuse the cached instance, avoiding repeated downloads and redundant memory usage.

**Example:**

```python
from functools import lru_cache
from transformers import pipeline

@lru_cache(maxsize=2)
def get_t5_pipeline():
    return pipeline("summarization", model="t5-base")
```

**Custom pipelines** are cached using a tuple of arguments to ensure hashability:

```python
def _kwargs_to_tuple(kwargs):
    return tuple(sorted(kwargs.items()))

@lru_cache(maxsize=8)
def get_custom_pipeline(task: str, model_name: str, kwargs_tuple=()):
    kwargs = dict(kwargs_tuple)
    return pipeline(task, model=model_name, **kwargs)
```

### Benefits

- **Performance:** Models are loaded once and reused, reducing latency.
- **Memory Efficiency:** Prevents multiple copies of the same model in memory.
- **Thread Safety:** `lru_cache` is safe for most FastAPI/Uvicorn deployments.

### Developer Usage

- Always use the provided loader functions (`get_t5_pipeline`, `get_bart_pipeline`, `get_pegasus_pipeline`, `get_custom_pipeline`) to benefit from caching.
- For custom pipelines, use the wrapper to ensure arguments are hashable.

---

## Logging

### How It Works

A consistent logging system is implemented via `Library/core/logger.py`. Each module or API endpoint initializes its own logger using `get_logger(__name__)`. The logger outputs messages in a standardized format and at the INFO level by default.

**Example:**

```python
from Library.core.logger import get_logger

logger = get_logger(__name__)
logger.info("Loading t5-base pipeline...")
logger.error("Failed to load t5-base pipeline: ...")
```

**Format:**  
`[timestamp] [LEVEL] module: message`

### Benefits

- **Debugging:** Quickly identify issues and trace execution.
- **Monitoring:** Track usage and performance.
- **Audit Trail:** Maintain records of important events and errors.

### Developer Usage

- Use `logger.info`, `logger.error`, and `logger.exception` in all modules and endpoints for key actions and error handling.
- Logs are especially important in API endpoints for tracking requests and failures.

---

## API Endpoints

### Authentication

All endpoints (except `/public`) require an API key via the `X-API-Key` header. The key is verified in `Library/core/security.py`.

**Example:**

```
X-API-Key: LaaS-Team
```

### Endpoints List

| Endpoint                        | Method | Description                                  | Auth Required |
|----------------------------------|--------|----------------------------------------------|--------------|
| `/transformers/public`           | GET    | Public test endpoint                         | No           |
| `/transformers/secure`           | GET    | Secure test endpoint                         | Yes          |
| `/transformers/summarize/t5`     | POST   | Summarize text using T5 model                | Yes          |
| `/transformers/summarize/bart`   | POST   | Summarize text using BART model              | Yes          |
| `/transformers/summarize/pegasus`| POST   | Summarize text using PEGASUS model           | Yes          |
| `/transformers/summarize/custom` | POST   | Summarize text using a custom model          | Yes          |

### Request/Response Examples

**Request:**

```http
POST /transformers/summarize/t5
Headers:
  X-API-Key: LaaS-Team
Body:
{
  "text": "Your long text here."
}
```

**Response:**

```json
{
  "summary": "The summarized text."
}
```

### Error Handling

- All errors are logged and returned as JSON with a `detail` field and appropriate HTTP status code.
- Example error response:
  ```json
  {
    "detail": "T5 summarization error"
  }
  ```

---

## Best Practices

- **Always use the provided loader functions** for model access to benefit from caching.
- **Check logs** for troubleshooting and monitoring.
- **Use the correct API key** for all secured endpoints.
- **Handle exceptions** gracefully and check API responses for error details.

---

## References

- [functools.lru_cache Documentation](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Transformers Documentation](https://huggingface.co/docs/transformers/index)

---

