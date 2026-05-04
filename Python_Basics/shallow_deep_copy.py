import copy

a=[[12,56,2],[67,4,8]]

j=copy.copy(a)

j[0][1]=99

print(j)
print(a)