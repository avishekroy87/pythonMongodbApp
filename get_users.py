from mongo_connector import MongoConnector

with MongoConnector() as db:
    print("Collections:", db.list_collection_names())
    users = list(db["users"].find())
    print(f"Found {len(users)} user(s)")
    for user in users:
        print(user)
