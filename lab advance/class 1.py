
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(f"Name: {self.name} , Age: {self.age}")
per1=student('ahmed',30)  
per2=student('saif',90)  
per3=student('adam',80)  
per4=student('yassine',30)  
per5=student('youssef',10)  
per1.show()
per2.show()
per3.show()
per4.show()
per5.show()

class bike:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def show(self):
        print(f"name:{self.name}, color:{self.color}")
bike1=bike('honda','red')
bike2=bike('marsedes','red')
bike3=bike('BMW','red')
bike4=bike('Toyota','red')
bike1.show()
bike2.show() 
bike3.show()
bike4.show()



        