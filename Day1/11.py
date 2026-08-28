class calculator:

    def __init__(self, first,second):
        self.first = first
        self.second = second

    def addition(self):
        return self.first + self.second

    def substraction(self):
            return self.first - self.second

    def multiplication(self):
            return self.first * self.second

    def division(self):
            return self.first / self.second

calculator1 = calculator(20, 30)
print(f"Addition is : {calculator1.addition()}")
print(f"Substracion is : {calculator1.substraction()}")
print(f"Multiplication is : {calculator1.multiplication()}")
print(f"Division is : {round(calculator1.division(), 2)}")
    