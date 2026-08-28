class car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.speed = 0

    def cal_accleration(self, amount):
        self.speed = self.speed + amount
        print("Car acclerate by:",self.speed)

    def cal_break(self, amount):
        self.speed = self.speed - amount
        print("Car speed Reduced by:", amount)

    def display_details(self):
        print(f"Current speed: {self.speed} km/h")
            
car1 = car("BMW", "m4")
car1.cal_accleration(50)
car1.display_details()
car1.cal_break(20)
car1.display_details()
