from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class PhotoUploadRequest(BaseModel):
    work_id: str = Field(min_length=1, max_length=100)
    district_id: str = Field(min_length=1, max_length=100)
    mandal_id: str = Field(min_length=1, max_length=100)

    file_name: str = Field(min_length=1, max_length=255)
    content_type: str
    file_size: int = Field(gt=0)

    latitude: Optional[float] = Field(default=None, ge=-90, le=90)
    longitude: Optional[float] = Field(default=None, ge=-180, le=180)
    description: Optional[str] = Field(default=None, max_length=1000)


class PhotoUploadResponse(BaseModel):
    photo_id: str
    bucket: str
    object_path: str
    signed_url: str
    token: str
    expires_in: int


class PhotoConfirmRequest(BaseModel):
    photo_id: str = Field(min_length=1, max_length=100)


class PhotoConfirmResponse(BaseModel):
    photo_id: str
    status: str
    message: str
