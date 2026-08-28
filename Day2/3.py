class Student:

    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        print("Name:", self.name)
        print("Marks:", self.__marks)

student1 = Student("Gourav",[60, 70, 80])
student1.get_marks()