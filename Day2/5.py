class employee:

    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
                return self.__salary

    def increased_salary(self, increasedsalary):
        if  increasedsalary > 0:
            self.__salary += increasedsalary
            print("Salary Increased.")
        else :
            print("Salary remains Same.")
            
employee1 = employee(25000)
print("Past Salary:", employee1.get_salary())
employee1.increased_salary(5000)
print("Increased salary:", employee1.get_salary())