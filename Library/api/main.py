from fastapi import FastAPI
from Library.api.routes import transformers_router
from Library.core.logger import get_logger
from Library.core.security import verify_api_key

# Initialize logger for the main application
logger = get_logger(__name__)

# Create the FastAPI app instance
app = FastAPI()

# Include routers
app.include_router(transformers_router.router, prefix="/transformers")
logger.info("Transformers router registered at /transformers")

# Optional: Add startup and shutdown event hooks
@app.on_event("startup")
async def startup_event():
    logger.info("FastAPI app startup complete.")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("FastAPI app shutdown triggered.")
