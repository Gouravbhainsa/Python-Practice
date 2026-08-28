class ractangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def cal_area(self):
        return self.length * self.breadth

    def cal_perimeter(self):
        return 2 * (self.length + self.breadth)

ractangle1 = ractangle(30, 40)
print(f"Area is :{ractangle1.cal_area()}")
print(f"Perimeter is :", ractangle1.cal_perimeter())
    