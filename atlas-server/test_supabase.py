from supabase import create_client
from app.core.config import settings

def test_supabase():
    if not settings.SUPABASE_URL:
        raise ValueError("SUPABASE_URL is missing")

    if not settings.SUPABASE_SERVICE_ROLE_KEY:
        raise ValueError("SUPABASE_SERVICE_ROLE_KEY is missing")

    client = create_client(
        settings.SUPABASE_URL,
        settings.SUPABASE_SERVICE_ROLE_KEY,
    )

    buckets = client.storage.list_buckets()

    print("SUCCESS: Supabase connected!")
    print("Project URL:", settings.SUPABASE_URL)
    print("Available buckets:")

    for bucket in buckets:
        print("-", bucket.name)

if __name__ == "__main__":
    test_supabase()
