class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
    def display(self):
        print("Student Name:", self.name)
        print("Student ID:", self.student_id)
        print("Student record displayed successfully")