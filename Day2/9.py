class person:

    def __init__(self, name):
        self._name = name
    
class student(person):
    def display_name(self):
        print("Name:",self._name)

student1 = student("Gourav")
student1.display_name()
