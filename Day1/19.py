class temperature:

    def __init__(self,celcius):
        self.celcius = celcius

    def fahrenheit(self):
        return print("Fehrenheit:",(self.celcius * (9 / 5)) + 32)

temp1 = temperature(25)
print("Celcius:",temp1.celcius)
temp1.fahrenheit()