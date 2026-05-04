a=10
b=2
try:
    print(a/b)
except ZeroDivisionError:
    print("Enter number greater than zero")
except NameError:
    print("Please define value for b")
except TypeError:
    print("Please provide integer value")
except Exception as e:
    print(e)
    print("Error")
else:
    print("No exception occurred program run in try block")
finally:
    print("Exception handling completed")