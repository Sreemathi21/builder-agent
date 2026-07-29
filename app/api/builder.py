from fastapi import APIRouter, HTTPException

from app.schemas.builder_schema import BuilderRequest
from app.services.builder_service import BuilderService


router = APIRouter()

builder_service = BuilderService()


@router.post("/builder/build")
def build(request: BuilderRequest):

    try:

        return builder_service.build_application(request)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )