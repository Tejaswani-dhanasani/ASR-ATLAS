from app.database.mongodb import (
    connect_to_mongodb,
    close_mongodb_connection,
    get_database,
)

try:
    connect_to_mongodb()
    db = get_database()

    print("SUCCESS: ASR ATLAS MongoDB connected!")
    print("Database:", db.name)
    print("Collections:", db.list_collection_names())

except Exception as error:
    print("MongoDB integration failed:", error)
    raise

finally:
    close_mongodb_connection()
