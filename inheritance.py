
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        print(f"Vehicle Brand: {self.brand}")
        print(f"Vehicle Model: {self.model}")


class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)  # Call parent constructor
        self.doors = doors

    
    def info(self):
        super().info()  # Call parent method
        print(f"Number of Doors: {self.doors}")


class Bike(Vehicle):
    def __init__(self, brand, model, type_bike):
        super().__init__(brand, model)
        self.type_bike = type_bike

    def info(self):
        super().info()
        print(f"Bike Type: {self.type_bike}")


my_car = Car("Toyota", "Corolla", 4)
my_bike = Bike("Yamaha", "R15", "Sports")

print("Car Details:")
my_car.info()
print("\nBike Details:")
my_bike.info()
