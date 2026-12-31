from pymongo import MongoClient, ASCENDING, DESCENDING
from app.core.config import settings

client = MongoClient(
    settings.MONGODB_URI,
    serverSelectionTimeoutMS=5000,
    connectTimeoutMS=5000,
    tz_aware=True,
)

database = client[settings.MONGODB_DATABASE]


def connect_to_mongodb():
    client.admin.command("ping")

    database.photo_metadata.create_index(
        [("photoId", ASCENDING)], unique=True
    )
    database.photo_metadata.create_index(
        [("workId", ASCENDING), ("createdAt", DESCENDING)]
    )
    database.photo_metadata.create_index(
        [("districtId", ASCENDING), ("mandalId", ASCENDING)]
    )

    database.documents.create_index(
        [("documentId", ASCENDING)], unique=True
    )
    database.damage_reports.create_index(
        [("reportId", ASCENDING)], unique=True
    )
    database.repair_records.create_index(
        [("repairId", ASCENDING)], unique=True
    )

    database.sync_operations.create_index(
        [("operationId", ASCENDING)], unique=True
    )
    database.sync_operations.create_index(
        [("userId", ASCENDING), ("createdAt", DESCENDING)]
    )
    database.sync_logs.create_index(
        [("createdAt", DESCENDING)]
    )
    database.sync_conflicts.create_index(
        [("conflictId", ASCENDING)], unique=True
    )
    database.audit_logs.create_index(
        [("createdAt", DESCENDING)]
    )
    database.import_jobs.create_index(
        [("jobId", ASCENDING)], unique=True
    )

    return True


def close_mongodb_connection():
    client.close()


def get_database():
    return database
