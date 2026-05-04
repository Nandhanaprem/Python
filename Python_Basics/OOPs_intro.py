class Cars:
    wheels_count=4 # class variable
    def __init__(self,n,b): # Builtin method that get automatically called when an object related to that class is created
        self.name=n  # name and brand are attributes
        self.brand=b
    def displaySpec(self):
        print("Model : ",self.name)
        print("Company : ",self.brand)

obj1=Cars("Thar","Mahindra")  #  This creates new object obj1 for class Cars

obj2=Cars("Jeep Compass","Jeep")

obj1.displaySpec()
print("------------------")
obj2.displaySpec()