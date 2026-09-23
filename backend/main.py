from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ollama_client import review_code
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins="http://localhost:5173",
    allow_methods=["*"],
    allow_headers=["*"],
)


class ReviewRequest(BaseModel):
    code: str


@app.post("/review")
def review_endpoint(request: ReviewRequest):
    return review_code(request.code)
