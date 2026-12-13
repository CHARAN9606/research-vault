from src.database import initialize_database, DB_PATH

initialize_database()

print("Database initialized successfully!")
print("Database location:", DB_PATH)