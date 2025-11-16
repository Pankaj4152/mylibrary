# Core Module Documentation

## Overview

The `core` module provides essential utilities and helper functions.

## Key Functionalities

- **Logger**: Consistent logging via `get_logger(name: str)`.
- **Security**: API key verification for FastAPI endpoints.
- **Tools**: File, regex, and datetime helpers (see `tools.py`).

## Example

```python
from Library.core.logger import get_logger
logger = get_logger(__name__)
logger.info("This is a log message.")
```

## Conclusion

See [API Reference](../api_reference.md) for details.