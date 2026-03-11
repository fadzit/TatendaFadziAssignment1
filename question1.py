#creating a vehicle class
vehicle = "general vehicle"

class Vehicle:
    def __init__(self, color, year, brand, model):
        self.color = color
        self.year = year
        self.brand = brand
        self.model = model

#defining a method
    def move(self):
        print(f"A {self.color} {self.year} {self.brand} {self.model} vehicle is moving fast across the street.")


class Car(Vehicle):
    def move(self) :
        print(f"A {self.color} {self.year} {self.brand} {self.model} car is driving fast across the street.")

class Bike(Vehicle):
    def move(self):
        print(f"A {self.color} {self.year} {self.brand} {self.model} bike is peddling fast across the street.")

#demonstration

#creating objects
car1 = Car("red", 2020, "ford", "ranger")
bike1 = Bike("blue", 1995, "honda", "CBR")

#calling the move function
car1.move()
bike1.move()