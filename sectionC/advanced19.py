#write a class "student" with attributes (name,marks) and a method to display details
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)


student_instance = Student("John", 85)

student_instance.display()