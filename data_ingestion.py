import pandas as pd
from pymongo import MongoClient
import os

# --- Configuration ---
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "procurement_db"
COLLECTION_NAME = "california_purchases"
CSV_FILE_PATH = "california_procurement.csv"

def load_data_to_mongodb():
    """Loads data from a CSV file into a MongoDB collection."""
    try:
        # Connect to MongoDB
        client = MongoClient(MONGO_URI)
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]

        print("Connected to MongoDB successfully.")

        # Load the CSV file
        if not os.path.exists(CSV_FILE_PATH):
            print(f"Error: CSV file not found at {CSV_FILE_PATH}")
            return

        df = pd.read_csv(CSV_FILE_PATH)
        df.fillna('', inplace=True) # Replace NaN values with empty strings

        # Convert DataFrame to a list of dictionaries (JSON-like documents)
        data_dict = df.to_dict('records')

        # Check if the collection is empty before inserting
        if collection.count_documents({}) > 0:
            print("Collection already contains data. Skipping insertion.")
        else:
            # Insert the documents into the collection
            collection.insert_many(data_dict)
            print(f"Successfully inserted {len(data_dict)} documents into the '{COLLECTION_NAME}' collection.")

        client.close()
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    load_data_to_mongodb()