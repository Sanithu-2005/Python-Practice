#a)

#I believe the output will be 5,7,12,10,2
num = 5
print(num)
num = num + 2
print(num)
num = num // 3 * 6
#Nearest whole number is given by //
print(num)
print(7 + 15 % 4)
#Modulus (%) gives us remainder
num = 24 // 3 // 4
print(num)

#b)
#i)

a = "Hello out there."
print(a)
b = 'Hello again.'
print(b)
result=a+b
print("The combined result is",result)

#ii)

total = 10
greet = 'Hello'
both = str(total) + greet
print(both)
# you cannot concatenate a string and an integer.
# used the built-in str() function (converts to string) to fix the error.

#iii)

print("A", end = ' ')
#leaves an empty space after ''
#A B C D 
print("B", end = ' ')
print("C", end = ' ')
print("D", end = ' ')


#iV)
a = '10'
b = '99'
c=a+b
print(c)

#Modified the above program so that it prints out the value 109
a = 10
b = 9
c=a+b
print(c)

#V)
a=24
b=17
print(f"First variable is currently {a}. The second variable is currently {b}")

#c)
#i)

a=85
b=12
c=5
result= a+b*c
print (f'The result is {result}')

#ii)

#find the average of three numbers
red=24
green=12
blue=63
greyscale_average = (red + green + blue) / 3
print (f'The greyscale value is {greyscale_average}')

#iii)

#find the total volume of two cubes
cube_1_side=11
cube_2_side=4
total_volume=(cube_1_side)**3+(cube_2_side)**3
print (f'The total volume of both cubes is {total_volume}')

#iv)

#find the total area of a trapezoid
a=10
b=12
h=7
Area=(a+b)*h/2
print (f'The area of the trapezoid is {Area}')

#V)
sphere_radius = 3.14
sphere_vol = (4/3) * 3.142 * (sphere_radius ** 3)

print(f"The volume of the sphere is {sphere_vol}")


#Additional Exercises

height_m=3
radius_m=2
pi=3.142
Volume_in_cubicMetres=(pi)*(radius_m)**2*height_m/3
print ("The volume of the cone is "+str(Volume_in_cubicMetres)+"cubic metres")
Volume_in_litres= Volume_in_cubicMetres*1000
print ("or "+str(Volume_in_litres)+"ltrs.")

