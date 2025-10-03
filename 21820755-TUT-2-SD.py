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
