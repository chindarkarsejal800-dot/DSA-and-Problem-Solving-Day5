class Student:
    @staticmethod
    def get_personal_detail(firstname,lastname):
        print("your personal detail:",firstname,lastname)

    @staticmethod
    def contact_detail(mob_no,roll_no):
        print("your contact details:",mob_no,roll_no)

Student.get_personal_detail("prashant","jha")
Student.contact_detail(9765941875,1001)
