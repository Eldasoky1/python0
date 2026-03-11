import math
class student:
    def __init__(self,name,student_id):
        self.name=name
        self.student_id=student_id
    def print(self):
            print(f'name:{self.name} student_id:{self.student_id}')
    def modify(self,name=None,student_id=None):
            if name:
                self.name=name
            if student_id:
                self.student_id=student_id
        
class course:
    def __init__(self,course_name,course_id):
        self.course_name=course_name
        self.course_id=course_id
    def print(self):
        print(f'course_id:{self.course_id} course_name:{self.course_name}')

class registrations:
    def __init__(self,student,course):
        self.student=student.student_id
        self.course=course.course_id
    def print(self):
        print(f'student_id:{self.student} course_id:{self.course}')
        
su1=student('ahmed',1)
su2=student('saif',2)
cours=course('math',4)
cours2=course('science',5)
su1.print()
su2.print()
cours.print()
cours2.print()
reg=registrations(su1,cours)
reg.print()
su1.modify('yassine',3)
su1.print()
reg=registrations(su1,cours)
#_____________________________________end exam1____________________________________
class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
        
    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def display(self):
        print(f'Rectangle: length={self.length}, width={self.width}, area={self.area()}, perimeter={self.perimeter()}')

class Circle:
    def __init__(self,radius):
        self.radius=radius
        
    def area(self):
        return math.pi * self.radius**2

    def perimeter(self):
        return 2 * math.pi * self.radius
    def display(self):
        print(f'the area of the circle is {math.pi*self.radius**2}')
        print(f'the perimeter of the circle is {2*math.pi*self.radius}')
class compare:
    def __init__(self,shape1,shape2):
        self.shape1=shape1
        self.shape2=shape2
    def compare_area(self):
        if self.shape1.area() > self.shape2.area():
            print("Shape 1 has a larger area than Shape 2")
        elif self.shape1.area() < self.shape2.area():
            print("Shape 2 has a larger area than Shape 1")
        else:
            print("Both shapes have the same area")
    def compare_perimeter(self):
        
        if self.shape1.area() > self.shape2.area():
            print("Shape 1 has a larger area than Shape 2")
        elif self.shape1.area() < self.shape2.area():
            print("Shape 2 has a larger area than Shape 1")
        else:
            print("Both shapes have the same area")

rect1=Rectangle(5,10)
rect2=Rectangle(3,7)

circle1=Circle(5)
circle2=Circle(3)
 
rect1.display()
rect2.display()
circle1.display()
circle2.display()

compare1 = compare(rect1, rect2)
compare1.compare_area()
compare1.compare_perimeter()

compare2 = compare(circle1, circle2)
compare2.compare_area()
compare2.compare_perimeter()

compare3 = compare(rect1, circle1)
compare3.compare_area()
compare3.compare_perimeter()