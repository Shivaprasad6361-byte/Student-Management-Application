class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
    def display(self):
        return f"Student: {self.name}, ID: {self.student_id}"