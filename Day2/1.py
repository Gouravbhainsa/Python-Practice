class student:

    def __init__(self, marks):
        self.__marks = marks

    def old_marks(self):
        return self.__marks

    def new_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            return self.__marks
        else:
            print("Invalid Entry.")

student1 = student(80)
print("Old Marks:", student1.old_marks())
student1.new_marks(110)
print("New Marks:", student1.old_marks())
    