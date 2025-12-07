class Book:
    def __init__(self, title, author, genre, year):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
    def display_details(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Genre: {self.genre}")
        print(f"Publication Year: {self.year}")
        print()
class BooksCollection:
    def __init__(self):
        self.books = [] 
    def add_book(self):
        print("Enter book details:")
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        genre = input("Genre: ").strip()
        while True:
            try:
                year = int(input("Year of Publication: "))
                break
            except ValueError:
                print("Invalid input. Please enter a valid year.")
        new_book = Book(title, author, genre, year)
        self.books.append(new_book)
        print(f"Book '{title}' added successfully!\n")
    def display_all_books(self):
        if not self.books:
            print("No books available.")
            return
        print("All Books:")
        for book in self.books:
            book.display_details()
    def search_by_title(self):
        search_title = input("Enter the title to search: ").strip()
        found = False
        for book in self.books:
            if book.title.lower() == search_title.lower():
                book.display_details()
                found = True
        if not found:
            print("Book not found.")
    def delete_book(self):
        title = input("Enter the title of the book to delete: ").strip()
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                print(f"Book '{title}' deleted successfully.")
                return
        print(f"No book found with the title '{title}'.")
    def display_books_by_author(self):
        author = input("Enter the author name: ").strip()
        found = False
        for book in self.books:
            if book.author.lower() == author.lower():
                book.display_details()
                found = True
        if not found:
            print(f"No books found for author '{author}'.")
    def display_books_by_genre(self):
        genre = input("Enter the genre: ").strip()
        found = False
        for book in self.books:
            if book.genre.lower() == genre.lower():
                book.display_details()
                found = True
        if not found:
            print(f"No books found in genre '{genre}'.")
    def display_books_by_year(self):
        try:
            year = int(input("Enter the year of publication: "))
            found = False
            for book in self.books:
                if book.year == year:
                    book.display_details()
                    found = True
            if not found:
                print(f"No books found for the year {year}.")
        except ValueError:
            print("Invalid input. Please enter a valid year.")
    def display_menu(self):
        print("\nAvailable Operations:")
        print("1. Add a Book")
        print("2. Display All Books")
        print("3. Search Book by Title")
        print("4. Delete a Book")
        print("5. Display Books by Author")
        print("6. Display Books by Genre")
        print("7. Display Books by Year")
        print("8. Exit")
        print()
def main():
    library = BooksCollection()
    while True:
        library.display_menu()
        try:
            choice = int(input("Choose an operation (1-8): "))
        except ValueError:
            print("Invalid choice. Please enter a number between 1 and 8.")
            continue
        if choice == 1:
            library.add_book()
        elif choice == 2:
            library.display_all_books()
        elif choice == 3:
            library.search_by_title()
        elif choice == 4:
            library.delete_book()
        elif choice == 5:
            library.display_books_by_author()
        elif choice == 6:
            library.display_books_by_genre()
        elif choice == 7:
            library.display_books_by_year()
        elif choice == 8:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a valid operation.")
if __name__ == "__main__":
    main()