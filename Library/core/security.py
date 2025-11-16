# Library/core/security.py

from fastapi import Header, HTTPException, Depends
from starlette.status import HTTP_403_FORBIDDEN

API_KEY = "LaaS-Team"  # In production, load from env
API_KEY_NAME = "X-API-Key"

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=HTTP_403_FORBIDDEN,
            detail="Invalid or missing API Key",
        )
