# exercise:1
import math
sides=int(input('enter the number of sides: \n'))
length=float(input('enter the lenght of each side:\n'))
if sides<3:
    print("the number of sides can't find area")
else:
    area=(sides*length**2)/(4*math.tan(math.pi/sides))
    print (f'the area ={area}')
print("_______________________________________________10_____________")
#exerecise:2 take the second and make it dd:hh:mm
time =int(input('enter the number of secondes ' ))
print(f' the time is {time//86400} days : {((time%86400)//3600)} hours: {((time%3600)//60)}minutes: {(time%60)}second')
print("____________________________________________________________")
#exercise:3 Celsius to kelvin
Celsius=int (input('enter the tempreture in Celsius: \n'))
kelvin=Celsius+273.15
print(f' the tempreture in kelvin is {kelvin}\n')
if kelvin<0:
    print('the temperature is invalid because it is below absolute zero')
elif kelvin==-273.15:
    print('the tempreture is absolute zero')
elif -273.15 < kelvin<0:
    print("the temperature is below freezing")
elif kelvin==0:
    print('the temperature is at the freezing point')           
elif 0<kelvin<100:
    print('the temperature is in the normal range')
elif kelvin==100:
    print('the temperature is at the boiling point')    
elif kelvin>100:
    print('that the temperature is above the boiling point')    
print("____________________________________________________________")
#exercise:4 buying items from store when items are many the cost is reduced
itmes=int(input('enter the number of items is: '))
if itmes<10:
    cost=itmes*12
    print(f'the cost is {cost}')
elif 10<=itmes<99:
    cost=itmes*10
    print(f'the cost is {cost}')
elif itmes>=100:
    cost=itmes*7
    print(f'the cost is {cost}')
print("___________end__lab1____________")


