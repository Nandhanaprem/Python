from my_package.number_module import is_even
from my_package import test_module

import math

print(math.sqrt(36))


num1=int(input("Enter the number : "))
num2=int(input("Enter the number : "))

print(test_module.add(num1,num2))

print(test_module.multiply(num1,num2))

if is_even(num1):
    print(num1,"is even")
else:
    print(num1,"is odd")

ob=test_module.A()
print(ob.add())