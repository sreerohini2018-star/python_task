#Write a program to demonstrate OOP with class and object (Student class with attributes and methods).
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

student_instance = Student("Bob", 75)
student_instance.display()