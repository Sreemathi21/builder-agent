from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.builder import router


app = FastAPI(
    title="Builder Agent",
    version="1.0.0",
    description="Docker Build Agent"
)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():

    return {
        "message": "Builder Agent Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


app.include_router(router)