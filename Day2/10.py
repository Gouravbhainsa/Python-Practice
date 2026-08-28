class Person:
    def __init__(self, age):
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, new_age):
        if new_age >= 0:
            self.__age = new_age
            print("Age updated successfully")
        else:
            print("Age cannot be negative")


person1 = Person(21)

print("Old Age:", person1.age)

person1.age = 22

print("New Age:", person1.age)