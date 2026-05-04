class Vehicle:
    count=0
    def __init__(self,owner,year):
        self.boss=owner
        self.production_year=year

class Car(Vehicle):
    def __init__(self,gear,door,fuel,owner,year):
        Vehicle.count+=1
        super().__init__(owner,year)
        self.is_automatic=gear
        self.door_count=door
        self.fuel_type=fuel

    def display(self):
        print("Owner : ",self.boss)
        print("Production year : ",self.production_year,"🗓️")
        print("Automatic : ",self.is_automatic)
        print("Door count : ",self.door_count)
        print("Fuel type : ",self.fuel_type,"⛽")
class Bike(Vehicle):
    def __init__(self,power,owner,year):
        super().__init__(owner,year)
        Vehicle.count+=1
        self.power=power

car1=Car(True,4,"Petrol","Abhishek",2024)

car1.display()

car2=Car(False,3,"Diesel","Ebin",2000)

car2.display()

bike=Bike("17 bhp","Joyal",2020)