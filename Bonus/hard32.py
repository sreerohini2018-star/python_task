#Write a program to demonstrate inheritance and method overriding.
class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        print("Hello from Child")  

child_instance = Child()
child_instance.greet()