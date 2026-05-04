import pickle

'''student={"name":"Alby","age":22,"course":"Python"}

with open("data.pkl","wb") as file:
    pickle.dump(student,file)'''

with open("data.pkl","rb") as file:
    my_obj=pickle.load(file)
    print(my_obj)