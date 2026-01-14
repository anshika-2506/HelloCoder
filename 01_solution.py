class Car:
    total_Car =0
    def __init__(self,brand,model):
        self.__brand = brand
        self.__model = model 
        Car.total_Car += 1

    def get_brand(self):
        return self.__brand +" "

    def full_name(self):                     #adding the methods to the  function
        return f"{self.__brand} {self.__model}"
    
    def fuel_type(self):
        return "petrol or Diesel"
    @staticmethod
    def general_description():
        return "car are the means of transport"
    @property
    def model(self):
        return self.__model
class ElectricCar(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric Charge" 
    

#my_Tesla = ElectricCar("Tesla","model s","85KWH")
#print(isinstance(my_Tesla,Car))
#print(isinstance(my_Tesla,ElectricCar))


#print(my_Tesla.brand)
#print(my_Tesla.full_name())
#print(my_Tesla.fuel_type())
 
#my_safari = Car("Tata","safari")
#my_safari.model = "Town"
#print(my_safari.fuel_type())

#print(Car.total_Car)
#print(my_safari.general_description())
#print(Car.general_description())


#my_Car =Car("Toyota","Corolla")
#print(my_safari.model)
#print(my_Car.full_name())

#my_new_Car = Car("Tata","Safari")
#print(my_new_Car.model)

class Battery:
    def battery_info(self):
        return "This is battery"
    
class Engine :
    def Engine_info(self):
        return "This is engine"
    
class ElectricCar2(Battery,Engine,Car):
    pass
my_new_Tesla = ElectricCar2("Tesla","Model s")
print(my_new_Tesla.battery_info())
print(my_new_Tesla.Engine_info())


    

