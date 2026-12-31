from fastapi import APIRouter, Depends, HTTPException

from app.modules.evidence.schemas import (
    PhotoUploadRequest,
    PhotoUploadResponse,
    PhotoConfirmRequest,
    PhotoConfirmResponse,
)
from app.modules.evidence.service import (
    create_photo_upload,
    confirm_photo_upload,
)


router = APIRouter(
    prefix="/photos",
    tags=["Photo & Evidence Management"],
)


def get_current_user_id():
    raise HTTPException(
        status_code=503,
        detail="Authentication is not integrated yet. "
               "Connect Hima Module 1 JWT authentication first."
    )


@router.post(
    "/upload-url",
    response_model=PhotoUploadResponse,
)
def request_photo_upload(
    request: PhotoUploadRequest,
    user_id: str = Depends(get_current_user_id),
):
    return create_photo_upload(request, user_id)


@router.post(
    "/confirm-upload",
    response_model=PhotoConfirmResponse,
)
def confirm_photo(
    request: PhotoConfirmRequest,
    user_id: str = Depends(get_current_user_id),
):
    return confirm_photo_upload(request.photo_id, user_id)
