"""Database Configuration Module

Defines connection settings and database configuration for MongoDB.
Update these values if your MongoDB instance is hosted remotely or
uses different credentials.
"""

# MongoDB connection string (local instance)
DB_URL = "mongodb://localhost:27017/"

# Database name for task storage
DATABASE_NAME = "task_db"

# Collection name for storing tasks
COLLECTION = "tasks"