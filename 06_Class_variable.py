# Add a class variable to Car that keeps track of the number of cars created
class Car:
    total_car = 0
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        Car.total_car +=1
    def full_name(self):
        return f"{self.brand} {self.model}"
    def fule_type(self):
        return "Petrol or Diesel"

class Electric_car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
    def fule_type(self):
        return "Electric Charge"

Electric_car("Tesla", "Model S", "500kWH")
Car("Tata", "Safari")
print(Car.total_car)