class laptop:

    def __init__(self, brand , ram, price):
        self.brand = brand
        self.ram = ram
        self.price = price

    def display_details(self):
        print(f"Brand: {self.brand}")
        print(f"RAM: {self.ram}")
        print(f"Price: {self.price}")

laptop1 = laptop("MAC", "M5 pro", 150000)
laptop2 = laptop("MICROSOFT", "i9", 150000)

if laptop1.price > laptop2.price:
    print("Expensive Laptop is:")
    laptop1.display_details()
elif laptop1.price < laptop2.price:
    print("Expensive Laptop is:")
    laptop2.display_details()
else:
    print(f"Both Laptops are same in price at {laptop1.price}.")