
from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="AI Text Improver API",
    description="A simple API that processes text using an LLM (summarize, rewrite, grammar correction).",
    version="1.0.0",
)

app.include_router(router)


@app.get("/")
def root():
    return {"message": "AI Text Improver API is running. See /docs for usage."}


