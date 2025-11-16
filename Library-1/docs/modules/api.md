# API Module Documentation

## Overview

The API module provides a FastAPI-based RESTful interface for interacting with the library.

## Endpoints

### Summarization

- `/transformers/summarize/t5` (POST): Summarize with T5.
- `/transformers/summarize/bart` (POST): Summarize with BART.
- `/transformers/summarize/pegasus` (POST): Summarize with PEGASUS.
- `/transformers/summarize/custom` (POST): Summarize with a custom model.

All endpoints require an API key in the `X-API-Key` header.

#### Example Request

```json
{
  "text": "Your text here.",
  "model": "t5-base"
}
```

#### Example Response

```json
{
  "summary": "The summarized text."
}
```

## Error Handling

Errors return a JSON object with a `detail` field.

## Conclusion

See [API Reference](../api_reference.md) for details.