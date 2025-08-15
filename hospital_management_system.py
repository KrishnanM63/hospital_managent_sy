class manus:
    def menu(self):
         
         print("Hospital Management System\n1.Add patient\n2.Add Doctor\n3.Schedul Appointment\n4.Generate Bill\n5.View Patients\n 6.Exit")


class main:
    def __init__(self,name,age,gender,phone,address):
     
       
        self.name=name
        self.age=age
        self.gender=gender
        self.phone=phone
        self.address=address
    def add(self):
      
       print(f"pation name:{self.name}\nage:{self.age}\n gender:{self.gender}\n phone:{self.phone}\n address:{self.address}")
class doctor:
    def __init__(self,name,spelist,phone):
        self.name=name
        self.spelist=spelist
        self.phone=phone
    def doctor(self):
        print(f"Doctor Name:{self.name}\nspeciallist of{self.spelist}\nPhone{self.phone}")
# class schedul:
#     def __init__(self,id,)          
while True:
    menus=manus()
    menus.menu()
    user_input=int(input("enter the chooice: "))
    if(user_input==1):
        name=input("enter your name:")
        age=int(input("enter your age:"))
        gender=input("enter the gender:")
        phone=int(input("enter your mobile number:"))
        address=input("enetr your address:")
        pationt_details_add=main(name,age,gender,phone,address)
    elif(user_input==2):
        name=input("Enter your name:")
        selist=input("Enter the speclist")
        phone=int(input("enter your phone number:"))
        doctor_detail=doctor(name,selist,phone)  
        doctor_detail.doctor()       


