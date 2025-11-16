from transformers import pipeline, Pipeline
from transformers.pipelines import PipelineException
from functools import lru_cache
from Library.core.logger import get_logger  
logger = get_logger(__name__)

# Caches the T5 summarization pipeline in memory for fast reuse.
@lru_cache(maxsize=2)
def get_t5_pipeline():
    """
    Load a T5 summarization pipeline.
    Returns:
        transformers.Pipeline: The T5 summarization pipeline.
    """
    logger.info("Loading t5-base pipeline...")
    try:
        return pipeline("summarization", model="t5-base")
    except Exception as e:
        logger.error(f"Failed to load t5-base pipeline: {e}")
        raise RuntimeError(f"Failed to load t5-base pipeline: {e}")

# Caches the BART summarization pipeline in memory for fast reuse.
@lru_cache(maxsize=2)
def get_bart_pipeline():
    """
    Load a BART summarization pipeline.
    Returns:
        transformers.Pipeline: The BART summarization pipeline.
    """
    logger.info("Loading bart pipeline...")
    try:
        return pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    except Exception as e:
        logger.error(f"Failed to load bart pipeline: {e}")
        raise RuntimeError(f"Failed to load distilbart pipeline: {e}")

# Caches the PEGASUS summarization pipeline in memory for fast reuse.
@lru_cache(maxsize=2)
def get_pegasus_pipeline():
    """
    Load a PEGASUS summarization pipeline.
    Returns:
        transformers.Pipeline: The PEGASUS summarization pipeline.
    """
    logger.info("Loading pegasus pipeline...")
    try:
        return pipeline("summarization", model="google/pegasus-cnn_dailymail")
    except Exception as e:
        logger.error(f"Failed to load pegasus pipeline: {e}")
        raise RuntimeError(f"Failed to load pegasus pipeline: {e}")

def _kwargs_to_tuple(kwargs):
    # Helper to convert kwargs dict to a sorted tuple for caching.
    # lru_cache requires all arguments to be hashable.
    return tuple(sorted(kwargs.items()))

# Caches custom pipelines based on task, model, and kwargs.
@lru_cache(maxsize=8)
def get_custom_pipeline(task: str, model_name: str, kwargs_tuple=()):
    """
    Build a custom Hugging Face pipeline.
    Args:
        task (str): The pipeline task, e.g., "summarization", "text-classification", etc.
        model_name (str): The model repo id or path.
        kwargs_tuple: Additional kwargs for the pipeline, as a tuple.
    Returns:
        transformers.Pipeline: The constructed pipeline.
    """
    logger.info(f"Building custom pipeline for task '{task}' and model '{model_name}'")
    try:
        kwargs = dict(kwargs_tuple)
        return pipeline(task, model=model_name, **kwargs)
    except Exception as e:
        raise RuntimeError(f"Failed to build custom pipeline for task '{task}' and model '{model_name}': {e}")

# External wrapper to allow passing kwargs as normal dicts.
def get_custom_pipeline_wrapper(task: str, model_name: str, **kwargs) -> Pipeline:
    return get_custom_pipeline(task, model_name, _kwargs_to_tuple(kwargs))