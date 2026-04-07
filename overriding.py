#####python supports both constructor and method
#####method overriding(parent and child realtionship must be there)
#####using super class method we can execute parent class method into child class method
####
##class Rbi:
##    def home_loan(self):
##        print("Home Loan = 7.5")
##
##    def carloan(self):
##        print("Car laon 8 %")
##
##class Sbi(Rbi):
##    def home_laon(self):
##        print("Sbi Provides home loan =6.5")
##        super().__init__()
##Obj = Sbi()        
##Obj.home_loan() #child method overrides the parent class method        
##
##
####
#####constructor overriding
####
####class Father:
####    def __init__(self):
####        print("Father := I am already at breakfast table")
####class Child(Father):
####    def __init__(self):
####        print("Child:=I will be late for breakfast")
####        #super().__init__()
####Obj=Child()        
