class Employee:
    def __init__(self):
        self.name="Ebin"
        self._place="Vypin"   # protected  attribute
        self.__age=25    # private attribute

ob=Employee()
print(ob._Employee__age)
print(ob._place)
