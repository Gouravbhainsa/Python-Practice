class result:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def cal_total(self):
        return sum(self.marks)

    def cal_percentage(self):
        return self.cal_total() / len(self.marks)

    def cal_grade(self):
        percentage = self.cal_percentage()
        if percentage >= 90 :
            return "A"
        elif percentage >= 70 :
            return "B"
        elif percentage >= 50 :
            return "C"
        elif percentage >= 30 :
            return "D"
        else:
            return "FAIL"

    def display_details(self):
        print(f"Student Name: {self.name}")
        print(f"Total Marks: {self.cal_total()}")
        print(f"Percentage: {self.cal_percentage()}")
        print(f"Grade: {self.cal_grade()}")

result1 = result("Gourav", [100, 90, 100, 80, 90])
result1.display_details()