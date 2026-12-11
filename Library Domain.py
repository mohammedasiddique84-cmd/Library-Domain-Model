class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f'title: {self.title}, author: {self.author}'

class Person:
    def __init__(self, name):
        self.name = name

class Member(Person):
    def __init__(self, name, member_id):
        super().__init__(name)
        self.member_id = member_id

book = Book("Python Crash Course", "Eric Matthes")
print(book)

member = Member("Siddique", "22S1278")
print(f"{member.name} ({member.member_id})")

class Loan:
    def __init__(self, book, member):
        self.book = book
        self.member = member

    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title}."

loan = Loan(book, member)
print(loan)