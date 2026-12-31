from functools import lru_cache

from supabase import create_client, Client
from app.core.config import settings


@lru_cache
def get_supabase_client() -> Client:
    if not settings.SUPABASE_URL:
        raise RuntimeError("SUPABASE_URL is missing")

    if not settings.SUPABASE_SERVICE_ROLE_KEY:
        raise RuntimeError("SUPABASE_SERVICE_ROLE_KEY is missing")

    return create_client(
        settings.SUPABASE_URL,
        settings.SUPABASE_SERVICE_ROLE_KEY,
    )


def create_photo_upload_url(bucket: str, object_path: str):
    client = get_supabase_client()

    return (
        client.storage
        .from_(bucket)
        .create_signed_upload_url(object_path)
    )
