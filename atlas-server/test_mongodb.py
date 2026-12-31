from pymongo import MongoClient

try:
    client = MongoClient(
        "mongodb://127.0.0.1:27017",
        serverSelectionTimeoutMS=5000
    )

    result = client.admin.command("ping")

    print("SUCCESS: MongoDB connected!")
    print(result)

    print("Databases:", client.list_database_names())

    client.close()

except Exception as error:
    print("FAILED: MongoDB connection error")
    print(error)
