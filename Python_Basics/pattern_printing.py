"""

1
2 1
3 2 1  
4 3 2 1
5 4 3 2 1


"""
'''rows=int(input("Enter the number of rows : "))
num=1
for r in range(1,rows+1):
    for c in range(r):
        print(num,end=" ")
        num+=1
    print("")'''

'''
        A
      A B
    A B C
  A B C D
A B C D E

'''
'''for r in range(5):
    c=65
    for d in range(r+1):
        print(chr(c),end=" ")
        c+=1
    print("")'''

rows=5
for r in range(1,rows+1):
    for sp in range(1,r):
        print(" ",end=" ")
    for st in range((rows-r)+1):
        print("*",end=" ")
    print("")