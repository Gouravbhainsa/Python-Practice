class product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_details(self):
        print(f"Product name: {self.name}")
        print(f"price: {self.price}")
        print(f"Quantity: {self.quantity}")

    def total_bill(self):
        return self.price * self.quantity

product1 = product("Macbook", 200000, 4)
product1.display_details()
print(f"Total Bill: {product1.total_bill()}")
