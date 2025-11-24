# PROGRAM NAME=updated_q7.py
# ---------------------------
# This program is about creating a basic car object that can store simple details about a car, such
# as its make, model, and year. When a new car is created, the program saves this information inside
# it. The car also has a function that can print out its details in the order “Year Make Model.” At
# the end of the program, a sample car is created using the information “Toyota Corolla 2020,” and
# the program prints out those details.

class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):
        print(self.year, self.make, self.model)


# Task 2
# Create an instance of the Car class and call describe_car

my_car = Car("Toyota", "Corolla", 2020)
my_car.describe_car()
