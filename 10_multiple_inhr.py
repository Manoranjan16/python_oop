# Create two classes battery and engine, and let the electric car class inherit from both demonstrating

class Car:
    total_car = 0
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_car +=1
    def full_name(self):
        return f"{self.__brand} {self.__model}"
    def fuel_type(self):
        return f"Petrol or diesel"
    
    @staticmethod #decorators
    def general_descirption(): #when using static method self not required
        return f"Cars are means of transport"
    @property 
    def model(self):
        return self.__model
    
class Electric_car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
    def fuel_type(self):
        return f"Battery charge"
    
class Battery:
     def battery_info(self):
         return "This is Battery"
class Engine:
    def engine_info(self):
         return "This is engine"
class Electric_car_2(Car, Battery, Engine):
    pass
    
# my_car = Car("Total", "Safari")
# Electric_car("Tesla", "Super S", "50kWH")
# print(Car.general_descirption())

my_new_car = Electric_car_2("Tesla", "Model S")
print(my_new_car.engine_info())
print(my_new_car.battery_info())

