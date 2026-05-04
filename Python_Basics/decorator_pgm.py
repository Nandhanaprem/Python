def decorate_greet(fun):
    def wrapper(**kwargs):
        print("Hello")
        fun(**kwargs)
    return wrapper

@decorate_greet
def greet(**kwargs):
    print(f"Hello {kwargs["name"]} , You are {kwargs["age"]} years old")

greet(age=25,name="Ebin")

"""
def decorate_greet(fun):
    def wrapper():
        print("Hello")
        fun()
    return wrapper

def greet():
    print("Good Evening")

w=decorate_greet(greet)
w()"""