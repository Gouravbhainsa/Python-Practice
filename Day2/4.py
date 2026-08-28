class Student:

    def __init__(self, marks):
        self.__marks = marks

    def old_marks(self):
        print("Old Marks:",self.__marks)

    def new_marks(self, marks):
        self.__marks = marks
        print(f"New Marks:,{self.__marks}")

student1 = Student([10, 20])
student1.old_marks()
student1.new_marks([20, 30])