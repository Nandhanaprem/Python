class ShoppingCart:
    def __init__(self,cust_name):
        self.name=cust_name
        self.items=[]

    def add_items(self,lap,price):
        self.items.append((lap,price))

    '''def calculate_discount(price):
        if price>1000:
            return price*.10
        else:
            return price*.5'''
    def calculate_total(self):
        print("Total : ")



ob=ShoppingCart("Ebin")

ob.add_items("Laptop",35000)
ob.add_items("Nokia 112",2500)
ob.add_items("Samsung s24",40000)
print(ob.items)
