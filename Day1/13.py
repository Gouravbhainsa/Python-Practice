class book :

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_details(self):
        print("Title: ", self.title)
        print("Author: ", self.author)
        print("Price: ", self.price)

book1 = book("Python Basics", "Amit", 2000)
book2 = book("Data Structures", " Rahul", 3000)
book3 = book("Database Management", "Neha", 1000)

book1.display_details()
book2.display_details()
book3.display_details()
