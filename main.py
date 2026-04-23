import data_handling as dh
import operations as op

def main():
    # load data at start
    dh.restore_data()
    
    while True:
        print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
        print("1. Add Book")
        print("2. Add User")
        print("3. Display Books")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Search Book")
        print("7. Backup Data")
        print("8. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            op.add_book()
        elif choice == '2':
            op.add_user()
        elif choice == '3':
            op.display_books()
        elif choice == '4':
            op.issue_book()
        elif choice == '5':
            op.return_book()
        elif choice == '6':
            op.search_book()
        elif choice == '7':
            dh.backup_data()
        elif choice == '8':
            # save data before exiting automatically
            print("Saving data and exiting...")
            dh.backup_data()
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()