# Write a program to demonstrate inheritance and method overriding.
class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def sound(self):  
        print("Dog barks")

animal_instance = Animal()
animal_instance.sound()

dog_instance = Dog()
dog_instance.sound()