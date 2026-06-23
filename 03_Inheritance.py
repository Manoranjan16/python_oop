# Create an Electric Car class that ineherits from the Car class and has been additional attribute battery size

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def full_name(self):
        return f" {self.brand} {self.model}"

class Electric_car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
        
my_car = Electric_car("Tesla", "Model S", "85kWH")

print(my_car.full_name())