# Identity operator is used to compare objects and their memory address
k=[12,"python",7.2]

c=[12,"python",7.2]

print(id(k))
print(id(c))

print(k is c)