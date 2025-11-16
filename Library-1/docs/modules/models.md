# Models Module Documentation

## Overview

The `models` module provides ML/DL functionalities, focusing on Hugging Face Transformers and PyTorch utilities.

## Structure

- **Transformers**: Summarization and other NLP tasks.
- **Torch**: PyTorch utilities.

## Transformers

### Built-in Summarization Pipelines

- **T5**: `get_t5_pipeline()`
- **BART**: `get_bart_pipeline()`
- **PEGASUS**: `get_pegasus_pipeline()`

All loader functions are memory-cached for efficiency.

#### Example

```python
from Library.models.transformers.loader import get_t5_pipeline
summarizer = get_t5_pipeline()
summary = summarizer("Your text here")[0]['summary_text']
```

### Dispatcher Function

```python
from Library.models.transformers.pipelines import summarize
summary = summarize("Your text here", model="bart")
```

### Custom Pipelines

```python
from Library.models.transformers.loader import get_custom_pipeline
custom = get_custom_pipeline("summarization", "your-model-name")
summary = custom("Your text here")[0]['summary_text']
```

## Torch

Utilities for PyTorch models (see `torchutils.py`).

## Conclusion

See [API Reference](../api_reference.md) for function signatures.