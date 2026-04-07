class Student:
    roll_no=101 #data member

    def studentData(self):#method / member function-----which we declared inside the class
        print("Student information")

        
obj = Student()
print(obj.roll_no)
obj.studentData()
