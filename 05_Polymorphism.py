# Modify the Car class to encapsulate the brand attribute, making it private, and provide a getter method for it
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    # def get_brand(self):
        # return self.__brand + "!"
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

my_car = Electric_car("Tesla", "Model S", "500kWH")
print(my_car.fule_type())

# print(my_car.get_brand())
# print(my_car.brand)
safari =  Car("Tata", "Safari")
print(safari.fule_type())