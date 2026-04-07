###static varaible-it is not dependent on object,it depends on class.
##delcared outside the class
##one static memory is dependent on one memory

class New:
    a = 10
    def __init__(self):
        self.name="Sejal"   #instance var
Obj1 = New()
Obj2 = New()
Obj3 = New()

print(Obj1.a)
print(Obj2.a)
print(Obj3.a)

New.a= 40
print(Obj1.a)
print(Obj2.a)
print(Obj3.a)

