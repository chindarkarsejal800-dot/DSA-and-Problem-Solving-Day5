##instance variable= depends on obj.seperate memory for each obj,

##class New:
##    def __init__(self):
##        self.a=10
##Obj1 = New()
##Obj2 = New()
##Obj3 = New()
##
##print(Obj1.a)
##print(Obj2.a)
##print(Obj3.a)
##Obj1.a=20
##print()
##print(Obj1.a)
##print(Obj2.a)
##print(Obj3.a)
##


#Declaring instance variable outside a class by using object

##class Student:
##    def __init__(self):
##        self.name="Sejal"
##        self.name=101
##
##    def getdata(self):
##        self.mb=7744071709
##
##Obj = Student()
##Obj.getdata()
##del Obj.mb
##Obj.branch="CS"
##print(Obj.__dict__)
##




