class Employee:
    def __init__(self, name = "tcs", salary = 30000):
        self.company = name
        self.salary = salary

    def display(self):
        print("Company:", self.company)
        print("Salary:", self.salary)

e1 = Employee()
e2 = Employee("Acenture", 40000)
e1.display()
e2.display()