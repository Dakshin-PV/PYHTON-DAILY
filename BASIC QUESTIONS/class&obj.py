# class car:
#     def __init__(self,brand,model,year):
#         self.brand=brand
#         self.model=model
#         self.year=year

#     def display_info(self):
#         print(f"My car brand and model is {self.brand} {self.model} and the year is {self.year}")
# cars = car("Defender","Octa","2027")
# cars.display_info()

class student():
    def __init__(self,name,age,sem):
        self.name = name
        self.age=age
        self.sem=sem
    def display_info(self):
        print(f"The student name is {self.name} and the age is {self.age}. he is cuurently {self.sem}rd sem")
student1 = student("Dakshin",20,3)
student2 = student("Sandesh",19,3)
student1.display_info()
student2.display_info()