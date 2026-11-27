class Book:

    def __init__(self, a, b):

        self.title = a
        self.author = b
        self.is_borrowed = False
         
    def borrow(self):
        self.is_borrowed = True
        print("This book was borrowed successfully!")
    def return_book(self):
        self.is_borrowed = False
        print("This book was returned successfully!")

Book1 = Book("The Great Gatsby", "F. Scott Fitzgerald")
Book2 = Book("To Kill a Mockingbird", "Harper Lee")
Book3 = Book("The Diary of a wimpy kid", "Jeff Kinney")

Book1.borrow()
Book1.return_book()

Book2.borrow()
Book2.return_book()

Book3.borrow()
Book3.return_book()

