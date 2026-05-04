def mainFun():
    name="Ebin"
    a=10
    print("Hi I am MainFun")
    def innerFun():
        nonlocal a
        a+=1
        course="Python"
        print("Hi",name)
    innerFun()

  
mainFun()

