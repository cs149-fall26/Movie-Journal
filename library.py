books = ['Project Hail Mary', 'The Hobbit', 'Sherlock Holmes', 'The Hobbit', 'Dune']

print("= Little Free Library =")
print(f"Count: {len(books)} book(s)")
print(books)
print()

book_find = input("Enter the title of a book to find: ")
count = books.count(book_find)
print(f'We have {count} copies of "{book_find}" available.')

index = int(input("Enter the index of a book to take: "))
book_taken = books.pop(index)
print(f'You took "{book_taken}".')
print(books)
print()

book_leave = input("What book would you like to leave? ")
books.append(book_leave)
print(books)