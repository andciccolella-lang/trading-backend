from fastapi import FastAPI
from api.validate import router as validate_router
from api.trading import router as trading_router

app = FastAPI(title="Trading Backend")

app.include_router(validate_router, prefix="/api")
app.include_router(trading_router, prefix="/api")
