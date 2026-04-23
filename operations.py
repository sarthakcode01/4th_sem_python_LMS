import datetime
from data_handling import books, users, issued_records

def add_book():
    print("\n--- Add New Book ---")
    bid = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    
    # simple dictionary structure
    book = {
        "id": bid,
        "title": title,
        "author": author,
        "status": "available"
    }
    books.append(book)
    print("Book added successfully.")

def add_user():
    print("\n--- Add New User ---")
    uid = input("Enter User ID: ")
    name = input("Enter User Name: ")
    
    user = {"id": uid, "name": name}
    users.append(user)
    print("User added.")

def display_books():
    print("\n--- Library Books ---")
    if len(books) == 0:
        print("No books in library.")
        return
    
    for b in books:
        print(f"ID: {b['id']} | Title: {b['title']} | Author: {b['author']} | Status: {b['status']}")

def issue_book():
    print("\n--- Issue Book ---")
    bid = input("Enter Book ID: ")
    uid = input("Enter User ID: ")
    
    # finding book
    found_book = None
    for b in books:
        if b['id'] == bid:
            found_book = b
            break
    
    if found_book is None:
        print("Book ID not found.")
        return
    
    if found_book['status'] == 'issued':
        print("Book is already issued.")
        return

    # calculate dates
    issue_date = datetime.date.today()
    due_date = issue_date + datetime.timedelta(days=7) # 7 days to return

    # update status
    found_book['status'] = 'issued'
    
    record = {
        "book_id": bid,
        "user_id": uid,
        "issue_date": str(issue_date),
        "due_date": str(due_date)
    }
    issued_records.append(record)
    print(f"Book Issued. Due Date: {due_date}")

def return_book():
    print("\n--- Return Book ---")
    bid = input("Enter Book ID to return: ")
    
    # finding the book to change status
    for b in books:
        if b['id'] == bid:
            b['status'] = 'available'
            break
    
    # finding record to calculate fine
    rec_found = None
    for r in issued_records:
        if r['book_id'] == bid:
            rec_found = r
            break
    
    if rec_found:
        due_date_str = rec_found['due_date']
        due_date = datetime.datetime.strptime(due_date_str, "%Y-%m-%d").date()
        today = datetime.date.today()
        
        # fine calculation
        fine = 0
        if today > due_date:
            days_late = (today - due_date).days
            fine = days_late * 2 # 2 rupees per day
            
            print(f"Book is {days_late} days late.")
            print(f"Total Fine: Rs. {fine}")
        else:
            print("Book returned on time. No fine.")
        
        issued_records.remove(rec_found)
    else:
        print("Book ID not found in issued records.")

def search_book():
    print("\n--- Search Book ---")
    print("1. Search by Title")
    print("2. Search by Author")
    ch = input("Enter choice: ")
    
    if ch == '1':
        txt = input("Enter title to search: ")
        for b in books:
            # mistake: this search is case sensitive
            if txt in b['title']:
                print(f"Found -> ID: {b['id']}, Title: {b['title']}")
    elif ch == '2':
        txt = input("Enter author to search: ")
        for b in books:
            if txt in b['author']:
                print(f"Found -> ID: {b['id']}, Author: {b['author']}")
    else:
        print("Invalid choice")