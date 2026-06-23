# Use a property decorator in the Car class to make the model attirbutre read-only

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
    
my_car = Car("Total", "Safari")
# Electric_car("Tesla", "Super S", "50kWH")
# print(Car.general_descirption())
my_car.__model = "Nexon"
print(my_car.model)


