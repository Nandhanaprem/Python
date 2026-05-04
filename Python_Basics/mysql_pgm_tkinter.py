import pymysql
from tkinter import *
window=Tk()


connection=pymysql.connect(user="root",host="localhost",password="admin",database="empdb",cursorclass=pymysql.cursors.DictCursor)

cursor=connection.cursor()


def newEmployee():

    n= emp_name.get()
    jd = join_date.get()
    s= salary.get()

    cursor.execute(f'INSERT INTO employee(emp_name,join_date,salary)VALUES("{n}","{jd}",{s})')
    print("New employee added")
    connection.commit()
Label(text="Employee Name").grid(row=0,column=0)
emp_name=Entry()
emp_name.grid(row=0,column=1)

Label(text="Join Date").grid(row=1,column=0)
join_date=Entry()
join_date.grid(row=1,column=1)
Label(text="Salary").grid(row=2,column=0)
salary=Entry()
salary.grid(row=2,column=1)



Button(text="Add Employee",command=newEmployee).grid(row=3,column=0,columnspan=2)
window.mainloop()