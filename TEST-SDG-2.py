##text1 = "Bruce's beard"
##text2 = 'Bruce\'s beard'
##print (text1)
##print (text2)

##hello = '''this is one line.
##another line.'''
##print(hello)
##print('this is one line.\n another line.')

###defining the function
###For inbuilt functions this def is in installation files
##def Add(x,y):
##    total=x+y
##    print(total)
##
###call the function
##Always place the call function after the definition
##Add(10,20)
##Add(20,30)

##def calcBoxVol(length,width,height):
##    vol=length*width*height
##    print("The volume is",vol)
##
##calcBoxVol(10,2,5)

###Intialize variables
##cost_of_item=0
##cash_paid=0
##change=0
##
###Input variables
##cost_of_item=float(input("Cost of Item?"))
##cash_paid=float(input("Cash Paid?"))
##
###Process
##change = cash_paid - cost_of_item
##
###Output
##change=round(change,3)
##print("The Change is",change)
##

##Limit to 2 decimal places (WAYS TO LIMIT DECIMAL POINTS)
##print(f"{num:.2f}")   # 3.14
#####to round this do round(change,3)

##total=0
##total+=5
##total+=8
##total+=2
##total+=3
##print(total)

###Exception Error Handleling
##a="1"
##try:
##    b= a+2
##    #because a is a string the program crashes due to runtime error of string and integer being added together
##    print("Hello")
##except ValueError:
##    #can have multiple error values
##    #Put specific error values on top
##    print(a,"is not a number)
##except:
##    #Instead of crashing this message will be showen here incase of a runtime error
##    print(a,"some other error")

##try:
##    n = int(input("Please enter an integer: "))
##except ValueError:
##    print("Requires a valid integer!")

##try:
##    x = 2 / 0
##except ZeroDivisionError:
##    print("Cannot divide by zero!")
