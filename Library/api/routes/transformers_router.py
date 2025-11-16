from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from Library.models.transformers.loader import (
    get_t5_pipeline,
    get_bart_pipeline,
    get_pegasus_pipeline,
    get_custom_pipeline,
)
from Library.core.logger import get_logger
from Library.core.security import verify_api_key

# All endpoints in this router require API key authentication.
router = APIRouter(dependencies=[Depends(verify_api_key)])
logger = get_logger(__name__)

# Request schema for summarization endpoints.
class SummarizationRequest(BaseModel):
    text: str
    model: str = "t5-base"  # Default for custom pipeline

@router.get("/public")
def public_endpoint():
    # Example public endpoint (no authentication required).
    return {"message": "Anyone can access this."}

@router.get("/secure")
def secure_endpoint():
    # Example secure endpoint (requires API key).
    return {"message": "You passed API key authentication."}

@router.post("/summarize/t5")
def summarize_with_t5(request: SummarizationRequest):
    logger.info("Received T5 summarization request.")
    logger.debug(f"Input text: {request.text[:100]}...")
    try:
        summarizer = get_t5_pipeline()
        summary = summarizer(request.text)[0]["summary_text"]
        logger.info("T5 summarization completed.")
        return {"summary": summary}
    except Exception as e:
        logger.exception("T5 summarization failed.")
        raise HTTPException(status_code=500, detail="T5 summarization error")

@router.post("/summarize/bart")
def summarize_with_bart(request: SummarizationRequest):
    logger.info("Received BART summarization request.")
    logger.debug(f"Input text: {request.text[:100]}...")
    try:
        summarizer = get_bart_pipeline()
        summary = summarizer(request.text)[0]["summary_text"]
        logger.info("BART summarization completed.")
        return {"summary": summary}
    except Exception as e:
        logger.exception("BART summarization failed.")
        raise HTTPException(status_code=500, detail="BART summarization error")

@router.post("/summarize/pegasus")
def summarize_with_pegasus(request: SummarizationRequest):
    logger.info("Received PEGASUS summarization request.")
    logger.debug(f"Input text: {request.text[:100]}...")
    try:
        summarizer = get_pegasus_pipeline()
        summary = summarizer(request.text)[0]["summary_text"]
        logger.info("PEGASUS summarization completed.")
        return {"summary": summary}
    except Exception as e:
        logger.exception("PEGASUS summarization failed.")
        raise HTTPException(status_code=500, detail="PEGASUS summarization error")

@router.post("/summarize/custom")
def summarize_with_custom(request: SummarizationRequest):
    logger.info(f"Received custom summarization request with model: {request.model}")
    logger.debug(f"Input text: {request.text[:100]}...")
    try:
        # Uses the custom pipeline loader for any model name.
        summarizer = get_custom_pipeline("summarization", request.model)
        summary = summarizer(request.text)[0]["summary_text"]
        logger.info(f"Custom summarization with model '{request.model}' completed.")
        return {"summary": summary}
    except Exception as e:
        logger.exception(f"Custom summarization with model '{request.model}' failed.")
        raise HTTPException(status_code=400, detail="Custom summarization error")
