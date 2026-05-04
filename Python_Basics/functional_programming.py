numbers=[2,3,5,8,1,6]

'''def Square(num):
    return num**2'''

'''squares=[]
for n in numbers:
    squares.append(Square(n))

print(squares)'''

squares=list(map(lambda num:num**2,numbers))
evens=list(filter(lambda num:True if num%2==0 else False,numbers))
print(squares)
print(evens)