from student import Student
from course import Course
from payment import Payment

student = Student("Shiva Reddy", 101)
course = Course("Data Science")
payment = Payment(30000)

print(student.display())
print(course.display())
print(payment.display())