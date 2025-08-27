# Activity 1: Smartphone Class with Inheritance

class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Device: {self.brand} {self.model}"


# Inherited class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Inherit from Device
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        return f"Calling {number}..."

    def charge(self, percent):
        self.battery = min(100, self.battery + percent)
        return f"Battery charged to {self.battery}%"

    def phone_info(self):
        return f"{self.device_info()}, Storage: {self.storage}GB, Battery: {self.battery}%"

phone1 = Smartphone("Samsung", "Galaxy S24", 256, 80)
print(phone1.phone_info())
print(phone1.make_call("08012345678"))
print(phone1.charge(15))

# Activity 2: Polymorphism Challenge with Vehicles

# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


# Derived classes
class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return "Sailing 🚤"


# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
