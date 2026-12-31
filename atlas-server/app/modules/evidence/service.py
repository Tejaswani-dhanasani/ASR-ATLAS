import re
import uuid
from datetime import datetime, timezone
from pathlib import PurePosixPath

from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from app.core.config import settings
from app.database.mongodb import get_database
from app.services.supabase_storage import get_supabase_client


ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
}

BUCKET_NAME = settings.SUPABASE_BUCKET_PHOTOS


def utc_now():
    return datetime.now(timezone.utc)


def validate_photo(file_name: str, content_type: str, file_size: int):
    if content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Only JPEG, PNG and WEBP photos are allowed.",
        )

    extension = PurePosixPath(file_name).suffix.lower()
    allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=415,
            detail="Unsupported photo file extension.",
        )

    max_size = settings.MAX_PHOTO_SIZE_MB * 1024 * 1024

    if file_size > max_size:
        raise HTTPException(
            status_code=413,
            detail=f"Photo exceeds the {settings.MAX_PHOTO_SIZE_MB} MB limit.",
        )


def safe_file_name(file_name: str) -> str:
    name = PurePosixPath(file_name).name
    name = re.sub(r"[^A-Za-z0-9._-]", "_", name)
    return name[:180] or "photo"


def create_photo_upload(request, user_id: str):
    validate_photo(
        request.file_name,
        request.content_type,
        request.file_size,
    )

    photo_id = str(uuid.uuid4())
    clean_name = safe_file_name(request.file_name)

    object_path = (
        f"{request.district_id}/"
        f"{request.mandal_id}/"
        f"{request.work_id}/"
        f"{photo_id}_{clean_name}"
    )

    try:
        client = get_supabase_client()
        upload_result = (
            client.storage
            .from_(BUCKET_NAME)
            .create_signed_upload_url(object_path)
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not create Supabase upload URL.",
        )

    signed_url = upload_result.get("signedURL")
    token = upload_result.get("token")

    if not signed_url or not token:
        raise HTTPException(
            status_code=502,
            detail="Supabase did not return a valid signed upload URL.",
        )

    now = utc_now()

    document = {
        "photoId": photo_id,
        "userId": user_id,
        "workId": request.work_id,
        "districtId": request.district_id,
        "mandalId": request.mandal_id,
        "bucket": BUCKET_NAME,
        "objectPath": object_path,
        "fileName": clean_name,
        "contentType": request.content_type,
        "fileSize": request.file_size,
        "latitude": request.latitude,
        "longitude": request.longitude,
        "description": request.description,
        "status": "PENDING_UPLOAD",
        "createdAt": now,
        "updatedAt": now,
    }

    try:
        get_database().photo_metadata.insert_one(document)
    except Exception:
        # The signed URL may already exist. Do not return it if
        # the metadata registration failed.
        raise HTTPException(
            status_code=500,
            detail="Could not register the pending photo upload.",
        )

    return {
        "photo_id": photo_id,
        "bucket": BUCKET_NAME,
        "object_path": object_path,
        "signed_url": signed_url,
        "token": token,
        "expires_in": settings.SIGNED_URL_EXPIRY_SECONDS,
    }


def confirm_photo_upload(photo_id: str, user_id: str):
    db = get_database()

    photo = db.photo_metadata.find_one({
        "photoId": photo_id,
        "userId": user_id,
    })

    if not photo:
        raise HTTPException(status_code=404, detail="Photo not found.")

    if photo["status"] == "UPLOADED":
        return {
            "photo_id": photo_id,
            "status": "UPLOADED",
            "message": "Photo was already confirmed.",
        }

    try:
        client = get_supabase_client()
        files = (
            client.storage
            .from_(photo["bucket"])
            .list(str(PurePosixPath(photo["objectPath"]).parent))
        )

        expected_name = PurePosixPath(photo["objectPath"]).name
        exists = any(item.get("name") == expected_name for item in files)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not verify the photo in Supabase Storage.",
        )

    if not exists:
        raise HTTPException(
            status_code=409,
            detail="Photo is not present in Storage yet. Upload it first.",
        )

    db.photo_metadata.update_one(
        {
            "photoId": photo_id,
            "userId": user_id,
            "status": "PENDING_UPLOAD",
        },
        {
            "$set": {
                "status": "UPLOADED",
                "updatedAt": utc_now(),
            }
        },
    )

    return {
        "photo_id": photo_id,
        "status": "UPLOADED",
        "message": "Photo upload confirmed successfully.",
    }
