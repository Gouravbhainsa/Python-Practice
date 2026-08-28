class circle:

    def __init__(self, radius):
        self.radius = radius

    def cal_area(self):
        return 3.14 * self.radius * self.radius

    def cal_circumference(self):
        return 2 * 3.14 * self.radius

circle1 = circle(12)
print(f"Area is : {round(circle1.cal_area(), 2)}")
print(f"Circumference is : {round(circle1.cal_circumference(), 2)}" )