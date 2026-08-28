class employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Employee name : {self.name}")
        print(f"Salary is : {self.salary}")

    def salary_with_bonus(self, amount):
        self.salary = self.salary + amount
        print(f"Salary with bonus is : {self.salary}")

employee1 = employee("Gourav Yadav", 25000)
employee1.display_details()
employee1.salary_with_bonus(5000)

        