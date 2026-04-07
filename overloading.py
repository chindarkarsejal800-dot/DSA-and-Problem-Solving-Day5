##overload-only operator , but not method and constructor
#if we are trying to declare multiple methods with same name and
#different number of arguments then python will always consider only 1
##class Arithmetic:littlebit error
##    def add(self,a):
##        print(a)
##    def add(self,a,b):
##        print(a+b)
##    def add(self,a,b,c):
##        print(a+b+c)
##Obj = Arithmetic()
##Obj.add(10)
##Obj.add(10,20)
##Obj.add(1,2,3)




##
##class Arithmetic:
##    def add(self,a=None,b=None,c=None):
##        if a!=None and b!=None and c!=None:
##            print(a+b)
##        elif a!=None and b!=None and c!=None:
##             print(a+b+c)
##        else:
##             print("Enter atleast two argument:")
##
##Obj = Arithmetic()
##Obj.add(10)
##Obj.add(10,20)
##Obj.add(1,2,3)



class Arithmetic:
    def __init__(self):
        print("there is no argument")
    def __init__(self,a):
        print("Passing one argument")
    def __init(self,a,b):
        print("passing two arguments")
        
Obj = Arithmetic()
Obj = Arithmetic(10)
Obj = Arithmetic(1,2)
