from src.library import Library

def print_menu():
    print("\nSimple Library — Menu")
    print("1. Add book")
    print("2. Update book")
    print("3. Remove book")
    print("4. Add borrower")
    print("5. Borrow book")
    print("6. Return book")
    print("7. Search books")
    print("8. Show availability")
    print("9. Exit")

def main():
    lib = Library()

    while True:
        print_menu()
        choice = input("Enter choice: ").strip()
        try:
            if choice == '1':
                title = input("Title: ")
                author = input("Author: ")
                isbn = input("ISBN: ")
                genre = input("Genre: ")
                qty = int(input("Quantity: "))
                lib.add_book(title, author, isbn, genre, qty)
                print("Book added/updated.")


            elif choice == '2':
                isbn = input("ISBN to update: ")
                title = input("New title (leave blank to skip): ")
                author = input("New author (leave blank to skip): ")
                genre = input("New genre (leave blank to skip): ")
                q = input("New quantity (leave blank to skip): ")
                qty = int(q) if q else None
                lib.update_book(isbn, title=title or None, author=author or None, genre=genre or None, quantity=qty)
                print("Book updated.")


            elif choice == '3':
                isbn = input("ISBN to remove: ")
                lib.remove_book(isbn)
                print("Book removed.")


            elif choice == '4':
                name = input("Borrower name: ")
                contact = input("Contact: ")
                member_id = input("Member ID (unique): ")
                lib.add_borrower(name, contact, member_id)
                print("Borrower added.")


            elif choice == '5':
                member_id = input("Member ID: ")
                isbn = input("ISBN: ")
                due = lib.borrow_book(member_id, isbn)
                print(f"Book borrowed. Due date: {due}")


            elif choice == '6':
                member_id = input("Member ID: ")
                isbn = input("ISBN: ")
                lib.return_book(member_id, isbn)
                print("Book returned.")


            elif choice == '7':
                qtype = input("Search by (title/author/genre): ").strip().lower()
                query = input("Query: ")
                if qtype == 'title':
                    res = lib.search_by_title(query)
                elif qtype == 'author':
                    res = lib.search_by_author(query)
                else:
                    res = lib.search_by_genre(query)
                if not res:
                    print("No books found.")
                else:
                    for b in res:
                        print(f"{b.title} — {b.author} — {b.isbn} — {b.genre} — qty: {b.quantity}")


            elif choice == '8':
                isbn = input("ISBN: ")
                avail = lib.availability(isbn)
                print(f"Available copies: {avail}")


            elif choice == '9':
                print("Goodbye")
                break


            else:
                print("Invalid choice")


        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    main()