my_list=[4,23,5,2,8,12]

length=len(my_list)

for i in range(0,length-1):
    for k in range(i,length):
        if my_list[i]>my_list[k]:
            my_list[i],my_list[k]=my_list[k],my_list[i]
print(my_list)