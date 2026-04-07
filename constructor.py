# condtructor- __init__(self)assign memory to object  , it call automatically calls.,object required memory only one time

#Defaulter constructor.internally default constructor is based
##class Demo:
##    def __init__(self):
##        print("I am Constructor")
##    def msg(self):
##        print("Hello Class")
##obj1=Demo()    


##
##class Demo:
##    def __init__(self):
##        print("I am Constructor")
##    def msg(self):
##        print("Hello Class")
##obj1=Demo()
##print(obj1)
##obj2=Demo()
##obj1.msg()


class Hod:
    def __init__(self):
        self.name="Sejal"
        self.age=21
        self.empid=2001
    def info(self):
        print("My name is:",self.name)
        print("My rollnumber is",self.age)
        print("My empid is",self.empid)
Obj1=Hod()
Obj1.info()


##class Hod:
##    def __init__(self,name,age,rollno):
##        self.name=name
##        self.age=age
##        self.empid=rollno
##    def show(self):
##        print("name =",self.name)
##        print("Age =",self.age)
##        print("EmpId =",self.empid)
##
##Obj=Hod("Arjun",45,101)
##Obj.show()



