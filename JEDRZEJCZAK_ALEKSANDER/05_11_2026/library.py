books = []

def add_book(books, title, author, year):
    books.append({"title": title, "author": author, "year": year})

add_book(books, "Leo Sound - A little traublemaker", "Adam Shooter", 2026)
add_book(books, "Glory", "Bartosz Gierek", 1980)
add_book(books, "Qou Vadis", "Jan Kochanowski", 1800)

def find_by_author(books, author):
    return [book for book in books if book["author"] == author]

def find_oldest_book(books):
    return min(books, key=lambda b: b["year"]) if books else None

def print_all_books(books):
    if not books:
        print("No books found.")
        return
    print("ALL BOOKS")
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['title']}\n   Author: {book['author']}\n   Year: {book['year']}\n")

print_all_books(books)

oldest = find_oldest_book(books)
if oldest:
    print("OLDEST BOOK")
    print(f"Title: {oldest['title']}\nAuthor: {oldest['author']}\nYear: {oldest['year']}")

author = input("Enter the author of the book: ")
result = find_by_author(books, author)

if result:
    print("SEARCH RESULTS")
    for book in result:
        print(f"{book['title']} ({book['year']}) - {book['author']}")
else:
    print("No books found for this author.")
