class mobile:
    category = "Electronics "

    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def display_details(self):
        print("category :", mobile.category)
        print("Brand:", self.brand)
        print("Price:", self.price)

mobile1 = mobile("samsung",70000)
mobile2 = mobile("iphone", 80000)

mobile1.display_details()
mobile2.display_details()