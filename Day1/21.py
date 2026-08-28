class movie_ticket:

    def __init__(self, name, price, seats):
        self.name = name
        self.price = price 
        self.seats = seats 

    def total_bill(self):
        return self.price * self.seats

    def display_details(self):
        print(f"Movie: {self.name}")
        print(f"Ticket Price: {self.price}")
        print(f"Number of Seats: {self.seats}")
        print(f"Total Amount: {self.total_bill()}")

movie_ticket1 = movie_ticket("Avengers", 350, 5)
movie_ticket1.display_details()

