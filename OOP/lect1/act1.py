from datetime import datetime, timedelta

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def mark_as_borrowed(self):
        self.available = False

    def mark_as_returned(self):
        self.available = True

class Member:
    def __init__(self, member_id, fullname, email):
        self.member_id = member_id
        self.fullname = fullname
        self.email = email
        self.borrowed_books = []

    def borrow_book(self, book):
        if not book.available:
            print(f"Err '{book.title}' unavailable")
            return False
        if len(self.borrowed_books) >= 3:
            print("Err reached max")
            return False
        
        self.borrowed_books.append(book)
        book.mark_as_borrowed()
        print(f"{book.title} borrowed")
        return True

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.mark_as_returned()
            print(f"{book.title} returned")
            return True
        print(f"Err not borrowed by {self.fullname}")
        return False

class Loan:
    def __init__(self, member, book, borrow_date):
        self.member = member
        self.book = book
        self.borrow_date = borrow_date
        self.due_date = borrow_date + timedelta(days=14)
        self.return_date = None

    def calculate_late_fee(self, actual_return_date):
        self.return_date = actual_return_date
        if self.return_date > self.due_date:
            overdue_days = (self.return_date - self.due_date).days
            return overdue_days * 1.0
        return 0.0
    
    
book1 = Book("Book1", "John", "ISBN1")
book2 = Book("Book2", "William", "ISBN2")
book3 = Book("Book3", "Monkey", "ISBN3")
book4 = Book("Banana", "Better Monkey", "ISBN4")

member1 = Member("001", "Goo Goo", "googoo@gmail.com")
member2 = Member("002", "Member Two", "member2@gmail.com")
member3 = Member("003", "Monkey Two", "monkey2@gmail.com")

member1.borrow_book(book1)
member1.borrow_book(book2)
member1.borrow_book(book3)

borrow_date = datetime(2023, 10, 1).date()
loan = Loan(member1, book1, borrow_date)

actual_return_date = datetime(2023, 10, 20).date()
late_fee = loan.calculate_late_fee(actual_return_date)
member1.return_book(book1)