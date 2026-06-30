# Student class
class Student:
    def __init__(self, name, roll_number, course):
        self.name = name
        self.roll_number = roll_number
        self.course = course

    def display_details(self):
        print("Student Details:")
        print(f"Name       : {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Course     : {self.course}")


class CollegeStudent(Student):
    def __init__(self, name, roll_number, course, semester):
        super().__init__(name, roll_number, course)
        self.semester = semester

    def display_details(self):
        super().display_details()
        print(f"Semester   : {self.semester}")

if __name__ == "__main__":
    student1 = Student("Bhiku", "101", "Python")
    student1.display_details()

    print("\n")

    college_student1 = CollegeStudent("Bhiku", "102", "Python", "4")
    college_student1.display_details()
    

