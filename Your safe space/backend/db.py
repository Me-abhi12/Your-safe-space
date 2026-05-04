from pymongo import MongoClient


# Replace with your connection string
MONGO_URI = "mongodb+srv://abhahanumantsingh_db_user:Abha%40%2123@cluster0.4uf7dbi.mongodb.net/?appName=Cluster0"




client = MongoClient(MONGO_URI)

# Create database
db = client["mental_health_db"]
journal_collection = db["journal"]

# Collections
users_collection = db["users"]
mood_collection = db["moods"]
journal_collection = db["journals"]
chat_collection = db["chat_logs"]
meditation_collection = db["meditation"]
dashboard_collection = db["dashboard"]
tools_collection = db["tool"]