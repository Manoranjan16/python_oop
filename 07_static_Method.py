# Add a static method to the car class that return a general description of a car

class Car:
    total_car = 0
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        Car.total_car +=1
    def full_name(self):
        return f"{self.brand} {self.model}"
    def fuel_type(self):
        return f"Petrol or diesel"
    
    @staticmethod #decorators
    def general_descirption(): #when using static method self not required
        return f"Cars are means of transport"
class Electric_car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
    def fuel_type(self):
        return f"Battery charge"
    
Car("Total", "Safari")
Electric_car("Tesla", "Super S", "50kWH")
# print(Car.general_descirption())
print(Car.full_name())

