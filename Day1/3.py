class student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = student("Gourav", 21)
student2 = student("Aman", 18)

print(f"My name is {student1.name}.")
print(f"My Brother's name is {student2.name}.")