class person:

    def __init__(self, name):
        self.__name = name

    def name(self):
        return self.__name
    
class student(person):
    def display_name(self):
        print("Name:",self.name())

student1 = student("Gourav")
student1.display_name()