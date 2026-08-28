class employee:

    def __init__(s, name, e_id, salary):
        s.name = name
        s.e_id = e_id
        s.salary = salary

    def display_details(s):
        print(f"Employee name : {s.name}")
        print(f"Employee id : {s.e_id}")
        print(f"Salary : {s.salary}")

employee1 = employee("Gourav Bhainsa", 108, 30000)
employee1.display_details()