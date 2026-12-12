from pymongo import MongoClient

# client = MongoClient(
#     "mongodb+srv://seesmwork_db_user:TT9jyLswTeUYaC7Z@maincluster.nnbdwyx.mongodb.net"
# )
client = MongoClient("mongodb://localhost:27017/")
database = client.get_database("clicks")
test_collection = database.get_collection("test")
totals_collection = database.get_collection("totals")

"""
test_collection.insert_one({"name": "Jesus", "title": "LORD"})
print(list(test_collection.find()))
"""

result = list(totals_collection.find())
print(result)
