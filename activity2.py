class student:
    grade=11
    name="Wafari"

    def introduction(self):
        print("I am a student")

    def details(self):
        print("My name is",self.name,"and I am in grade",self.grade)

ob=student()
ob.introduction()
ob.details()
