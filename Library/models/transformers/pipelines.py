from .loader import (
    get_t5_pipeline,
    get_bart_pipeline,
    get_pegasus_pipeline,
    get_custom_pipeline,
)
from Library.core.logger import get_logger
logger = get_logger(__name__)

# Summarizes text using the T5 model.
def summarize_with_t5(text, **kwargs):
    logger.info("Summarizing with T5...")
    """
    Summarize text using the T5 model.
    Args:
        text (str): The text to summarize.
        **kwargs: Additional keyword arguments for the summarization pipeline.
    Returns:
        str: The summarized text.
    """
    try:
        summarizer = get_t5_pipeline()
        return summarizer(text, **kwargs)[0]['summary_text']
        logger.info("T5 summarization completed.")
    except Exception as e:
        logger.exception(f"T5 summarization failed: {e}")
        raise RuntimeError(f"T5 summarization failed: {e}")

# Summarizes text using the BART model.
def summarize_with_bart(text, **kwargs):
    logger.info("Starting summarization with BART.")
    """
    Summarize text using the BART model.
    Args:
        text (str): The text to summarize.
        **kwargs: Additional keyword arguments for the summarization pipeline.
    Returns:
        str: The summarized text.
    """
    try:
        summarizer = get_bart_pipeline()
        return summarizer(text, **kwargs)[0]['summary_text']
        logger.info("BART summarization completed.")
    except Exception as e:
        logger.exception(f"Bart summarization failed: {e}")
        raise RuntimeError(f"Bart summarization failed: {e}")

# Summarizes text using the PEGASUS model.
def summarize_with_pegasus(text, **kwargs):
    logger.info("Starting summarization with PEGASUS.")
    """
    Summarize text using the PEGASUS model.
    Args:
        text (str): The text to summarize.
        **kwargs: Additional keyword arguments for the summarization pipeline.
    Returns:
        str: The summarized text.
    """
    try:
        summarizer = get_pegasus_pipeline()
        return summarizer(text, **kwargs)[0]['summary_text']
        logger.info("Pegasus summarization completed.")
    except Exception as e:
        logger.exception(f"Pegasus summarization failed: {e}")
        raise RuntimeError(f"Pegasus summarization failed: {e}")

# Dispatcher function to select summarization model.
def summarize(text, model: str = "t5", **kwargs):
    logger.info(f"Summarizing text... with model: {model}")
    """
    Summarizes the given text using the specified model.

    Args:
        text (str): The input text to be summarized.
        model (str, optional): The summarization model to use. 
            Supported values are "t5", "bart", or "pegasus". Defaults to "t5".
        **kwargs: Additional keyword arguments passed to the underlying summarization function.

    Returns:
        str: The summarized text.

    Raises:
        ValueError: If an unknown model is specified.
        RuntimeError: If summarization fails due to an internal error.
    """
    try:
        if model == "t5":
            return summarize_with_t5(text, **kwargs)
        elif model == "bart":
            return summarize_with_bart(text, **kwargs)
        elif model == "pegasus":
            return summarize_with_pegasus(text, **kwargs)
        else:
            logger.error(f"Unsupported model specified: {model}")
            raise ValueError(f"Unknown model: {model}")
    except Exception as e:
        logger.exception("Summarization failed at dispatcher level.")
        raise RuntimeError(f"Summarization failed: {e}")

# Builds a custom pipeline for any supported Hugging Face task/model.
def build_custom_pipeline(task: str, model_name: str, **pipeline_kwargs):
    logger.info(f"Building custom pipeline for task '{task}' and model '{model_name}'")
    """
    Builds and returns a custom pipeline for a specified task and model.

    Args:
        task (str): The task type for which the pipeline is being built (e.g., "text-classification", "translation").
        model_name (str): The name or identifier of the model to use in the pipeline.
        **pipeline_kwargs: Additional keyword arguments to configure the pipeline.

    Returns:
        object: An instance of the custom pipeline for the specified task and model.
    """
    try:
        pipeline = get_custom_pipeline(task, model_name, **pipeline_kwargs)
        logger.info("Custom pipeline built successfully.")
        return pipeline
    except Exception as e:
        logger.exception("Custom pipeline build failed.")
        raise RuntimeError(f"Custom pipeline build failed: {e}")