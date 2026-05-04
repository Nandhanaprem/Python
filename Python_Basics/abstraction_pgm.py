from abc import ABC,abstractmethod

class A(ABC):
    def __init__(self):
        self.name="Ebin"
    @abstractmethod
    def display(self):
        pass

class B(A):
    def display(self):
        print(self.name)


ob=B()

ob.display()