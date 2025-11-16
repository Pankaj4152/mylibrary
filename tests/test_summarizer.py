import pytest
from Library.models.transformers.pipelines import summarize

def test_t5_summarization():
    text = "The quick brown fox jumps over the lazy dog. This is a test sentence for summarization."
    summary = summarize(text, model="t5", max_length=20, min_length=5)
    assert isinstance(summary, str)
    assert len(summary) > 0

def test_bart_summarization():
    text = "The quick brown fox jumps over the lazy dog. This is a test sentence for summarization."
    summary = summarize(text, model="bart", max_length=20, min_length=5)
    assert isinstance(summary, str)
    assert len(summary) > 0

# def test_pegasus_summarization():
#     text = "The quick brown fox jumps over the lazy dog. This is a test sentence for summarization."
#     summary = summarize(text, model="pegasus", max_length=20, min_length=5)
#     assert isinstance(summary, str)
#     assert len(summary) > 0