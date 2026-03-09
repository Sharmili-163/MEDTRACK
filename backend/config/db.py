from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/medtrack")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client["medtrack"]

# Collections
users_collection = db["users"]
doctors_collection = db["doctors"]
patients_collection = db["patients"]
appointments_collection = db["appointments"]
medical_records_collection = db["medical_records"]
notifications_collection = db["notifications"]
reviews_collection = db["reviews"]


def init_indexes():
    """Create indexes - call after MongoDB is confirmed running."""
    try:
        users_collection.create_index("email", unique=True)
        doctors_collection.create_index("userId")
        patients_collection.create_index("userId")
        appointments_collection.create_index("patientId")
        appointments_collection.create_index("doctorId")
        reviews_collection.create_index("doctorId")
        print("[OK] MongoDB indexes created successfully")
    except Exception as e:
        print(f"[WARNING] Could not create indexes (is MongoDB running?): {e}")


def get_db():
    return db
