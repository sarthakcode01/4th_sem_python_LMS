import json
import os

# global lists to hold data
books = []
users = []
issued_records = []

FILENAME = "library_data.json"

def backup_data():
    # combining all data into one dictionary
    data = {
        "books_key": books,
        "users_key": users,
        "issued_key": issued_records
    }
    try:
        with open(FILENAME, 'w') as f:
            json.dump(data, f, indent=4)
        print("Data backup successful.")
    except:
        print("Error writing file.")

def restore_data():
    global books, users, issued_records
    if not os.path.exists(FILENAME):
        print("No backup file found. Starting fresh.")
        return

    try:
        with open(FILENAME, 'r') as f:
            data = json.load(f)
        
        # loading data back to lists
        books = data.get("books_key", [])
        users = data.get("users_key", [])
        issued_records = data.get("issued_key", [])
        print("Data restored successfully.")
    except json.JSONDecodeError:
        print("Error reading file. File might be corrupt.")