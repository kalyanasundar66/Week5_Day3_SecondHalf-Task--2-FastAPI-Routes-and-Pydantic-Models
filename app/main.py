from uuid import uuid4

from fastapi import FastAPI, Request
from .routes import router
from .models import ChatRequest


app = FastAPI(
    title="FastAPI Routes and Pydantic Models",
    description="Learning FastAPI routes, path parameters and Pydantic validation.",
    version="1.0.0"
)


# Middleware: Add a unique request ID to every response.
@app.middleware("http")
async def add_request_id(request: Request, call_next):

    request_id = str(uuid4())

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id

    return response


# Register API routes.
app.include_router(router)


@app.get("/")
async def home():
    return {
        "message": "FastAPI Routes and Pydantic Models API",
        "docs": "/docs",
        "status": "running"
    }
    
@app.get("/model-demo")
async def model_demo():

    # model_validate(): Validate and create a Pydantic model
    chat_request = ChatRequest.model_validate({
        "message": "Hello FastAPI"
    })

    # model_dump(): Convert the Pydantic model into a dictionary
    return chat_request.model_dump()