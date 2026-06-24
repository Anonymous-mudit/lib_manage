import mysql.connector

# Database Connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="library"
)

cursor = con.cursor()

while True:

    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    # Add Book
    if choice == 1:
        title = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        quantity = int(input("Enter Quantity: "))

        sql = "INSERT INTO books(title, author, quantity) VALUES(%s,%s,%s)"
        values = (title, author, quantity)

        cursor.execute(sql, values)
        con.commit()

        print("Book Added Successfully!")

    # Show Books
    elif choice == 2:

        cursor.execute("SELECT * FROM books")

        books = cursor.fetchall()

        print("\nID\tTitle\t\tAuthor\t\tQuantity")

        for book in books:
            print(book[0], "\t", book[1], "\t", book[2], "\t", book[3])

    # Search Book
    elif choice == 3:

        name = input("Enter Book Name: ")

        sql = "SELECT * FROM books WHERE title=%s"

        cursor.execute(sql, (name,))

        book = cursor.fetchone()

        if book:
            print("\nBook Found")
            print("ID :", book[0])
            print("Title :", book[1])
            print("Author :", book[2])
            print("Quantity :", book[3])
        else:
            print("Book Not Found")

    # Issue Book
    elif choice == 4:

        book_id = int(input("Enter Book ID: "))

        cursor.execute("SELECT quantity FROM books WHERE id=%s", (book_id,))
        result = cursor.fetchone()

        if result:

            if result[0] > 0:

                cursor.execute(
                    "UPDATE books SET quantity=quantity-1 WHERE id=%s",
                    (book_id,)
                )

                con.commit()

                print("Book Issued Successfully!")

            else:
                print("Book Not Available")

        else:
            print("Book Not Found")

    # Return Book
    elif choice == 5:

        book_id = int(input("Enter Book ID: "))

        cursor.execute(
            "UPDATE books SET quantity=quantity+1 WHERE id=%s",
            (book_id,)
        )

        con.commit()

        print("Book Returned Successfully!")

    # Delete Book
    elif choice == 6:

        book_id = int(input("Enter Book ID: "))

        cursor.execute("DELETE FROM books WHERE id=%s", (book_id,))

        con.commit()

        print("Book Deleted Successfully!")

    # Exit
    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
