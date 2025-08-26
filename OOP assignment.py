# Assignment: Classes, Inheritance, and Polymorphism

# Activity 1: Design Your Own Class


# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery
    
    def make_call(self, number):
        print(f"📞 Calling {number} from {self.device_info()}...")
    
    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"🔋 Battery charged to {self.battery}%")

# Creating smartphone objects
phone1 = Smartphone("Apple", "iPhone 14", "128GB", 50)
phone2 = Smartphone("Samsung", "Galaxy S23", "256GB", 80)

# Testing smartphone methods
print("=== Smartphone Demo ===")
phone1.make_call("0241234567")
phone1.charge(30)

phone2.make_call("0559876543")
print()

# Activity 2: Polymorphism Challenge

class Animal:
    def move(self):
        pass  # Base method (to be overridden)

class Dog(Animal):
    def move(self):
        print("🐕 Dog runs on 4 legs.")

class Bird(Animal):
    def move(self):
        print("🐦 Bird flies in the sky.")

class Fish(Animal):
    def move(self):
        print("🐟 Fish swims in water.")

# Polymorphism in action
print("=== Animal Polymorphism Demo ===")
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
