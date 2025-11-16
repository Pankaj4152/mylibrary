# Usage Guide for mystacklib

## Overview

This document provides examples and guidelines on how to use the `mystacklib` library, including code snippets and best practices.

## Getting Started

Install the library as per the [Installation Guide](installation.md).

## Example Usage

### 1. Importing the Library

```python
from Library.models.transformers.loader import get_t5_pipeline
from Library.models.transformers.pipelines import summarize
```

### 2. Using the Transformers Module

#### Summarization with Built-in Models

```python
# Summarize with T5
summarizer = get_t5_pipeline()
summary = summarizer("Your long text here")[0]['summary_text']

# Summarize with BART
from Library.models.transformers.loader import get_bart_pipeline
bart_summarizer = get_bart_pipeline()
summary = bart_summarizer("Your long text here")[0]['summary_text']

# Summarize with PEGASUS
from Library.models.transformers.loader import get_pegasus_pipeline
pegasus_summarizer = get_pegasus_pipeline()
summary = pegasus_summarizer("Your long text here")[0]['summary_text']
```

#### Summarization with Dispatcher

```python
from Library.models.transformers.pipelines import summarize

text = "Your long text here."
summary = summarize(text, model="t5", max_length=60, min_length=10)
# model can be "t5", "bart", or "pegasus"
```

#### Custom Model Summarization

```python
from Library.models.transformers.loader import get_custom_pipeline

custom_summarizer = get_custom_pipeline("summarization", "your-model-name")
summary = custom_summarizer("Your text here")[0]['summary_text']
```

### 3. Using the Vision Module

```python
from Library.vision.detector import YOLODetector

detector = YOLODetector()
results = detector.detect("path/to/image.jpg")
```

## Best Practices

- **Caching**: All model loader functions use in-memory caching for performance.
- **Error Handling**: Use try/except blocks to handle exceptions from model loading or inference.
- **API Usage**: For REST API usage, see [API Module](modules/api.md).

## Conclusion

For more details, see the [API Reference](api_reference.md) and module docs.