class student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

student1 = student("Gourav", 85)
print(f"Student name : {student1.name}")
print(f"Marks : {student1.marks}")