# Boolean

print(False)
# print(true) #error

# one thing you will note here unlike javascript if we use small 't' in boolean it will give error
# must use T and F in boolean

#operators

# all assignment operators we can check from w3school and Arithmetic Operators are same like + - / * we use every day but the different i will mention here

# Modulus(%): a % b
# Floor division(//): a // b
# Exponentiation(**): a ** b


# print('Addition: ', 1 + 2)        # 3
# print('Subtraction: ', 2 - 1)     # 1
# print('Multiplication: ', 2 * 3)  # 6
# print ('Division: ', 4 / 2)       # 2.0  Division in Python gives floating number
# print('Division: ', 6 / 2)        # 3.0         
# print('Division: ', 7 / 2)        # 3.5
# print('Division without the remainder: ', 7 // 2)   # 3,  gives without the floating number or without the remaining
# print ('Division without the remainder: ',7 // 3)   # 2
# print('Modulus: ', 3 % 2)         # 1, Gives the remainder
# print('Exponentiation: ', 2 ** 3) # 8 it means 2 * 2 * 2

# # Complex numbers
# print('Complex number: ', 1 + 1j)
# print('Multiplying complex numbers: ',(1 + 1j) * (1 - 1j))

# Let's declare a variable and assign a number data type. I am going to use single character variable but remember do not develop a habit of declaring such types of variables. Variable names should be all the time mnemonic.

# Declaring the variable at the top first

a = 3 # a is a variable name and 3 is an integer data type
b = 2 # b is a variable name and 3 is an integer data type

# Arithmetic operations and assigning the result to a variable
# total = a + b
# diff = a - b
# product = a * b
# division = a / b
# remainder = a % b
# floor_division = a // b
# exponential = a ** b

# I should have used sum instead of total but sum is a built-in function - try to avoid overriding built-in functions
# print(total) # if you do not label your print with some string, you never know where the result is coming from
# print('a + b = ', total)
# print('a - b = ', diff)
# print('a * b = ', product)
# print('a / b = ', division)
# print('a % b = ', remainder)
# print('a // b = ', floor_division)
# print('a ** b = ', exponential)


# Calculating area of circle,rectangle,weight of object,density of liquid

# radius=10
# area_of_circle=3.14*radius**2
# print(area_of_circle)

# length=10
# width=20
# area_of_rectangle=length*width
# print(area_of_rectangle)

# mass = 75
# gravity = 9.81
# weight=(mass*gravity)
# print(weight,'N') # Adding unit to the weight

# mass = 75 # in Kg
# volume = 0.075 # in cubic meter
# density = mass / volume # 1000 Kg/m^3
# print(density, 'Kg/m^3') # Adding unit to the density

# comparison operator

# print(3 > 2)     # True, because 3 is greater than 2
# print(3 >= 2)    # True, because 3 is greater than 2
# print(3 < 2)     # False,  because 3 is greater than 2
# print(2 < 3)     # True, because 2 is less than 3
# print(2 <= 3)    # True, because 2 is less than 3
# print(3 == 2)    # False, because 3 is not equal to 2
# print(3 != 2)    # True, because 3 is not equal to 2
# print(len('mango') == len('avocado'))  # False
# print(len('mango') != len('avocado'))  # True
# print(len('mango') < len('avocado'))   # True
# print(len('milk') != len('meat'))      # False
# print(len('milk') == len('meat'))      # True
# print(len('tomato') == len('potato'))  # True
# print(len('python') > len('dragon'))   # False


# # Comparing something gives either a True or False

# print('True == True: ', True == True)
# print('True == False: ', True == False)
# print('False == False:', False == False)


# In addition to the above comparison operator Python uses:

# is: Returns true if both variables are the same object(x is y)
# is not: Returns true if both variables are not the same object(x is not y)
# in: Returns True if the queried list contains a certain item(x in y)
# not in: Returns True if the queried list doesn't have a certain item(x not in y)

# print('1 is 1', 1 is 1)                   # True - because the data values are the same
# print('1 is not 2', 1 is not 2)           # True - because 1 is not 2
# print('A in Asabeneh', 'A' in 'Asabeneh') # True - A found in the string
# print('B not in Asabeneh', 'B' in 'Asabeneh') # False - there is no uppercase B /Case sensitive
# print('coding' in 'coding for all') # True - because coding for all has the word coding
# print('a in an:', 'a' in 'an')      # True
# print('4 is 2 ** 2:', 4 is 2 ** 2)   # True

# we usually got error on using is,is not with integers.Be careful


# Logical operators

# print(3 > 2 and 4 > 3) # True - because both statements are true
# print(3 > 2 and 4 < 3) # False - because the second statement is false
# print(3 < 2 and 4 < 3) # False - because both statements are false
# print('True and True: ', True and True)
# print(3 > 2 or 4 > 3)  # True - because both statements are true
# print(3 > 2 or 4 < 3)  # True - because one of the statements is true
# print(3 < 2 or 4 < 3)  # False - because both statements are false
# print('True or False:', True or False)
# print(not 3 > 2)     # False - because 3 > 2 is true, then not True gives False
# print(not True)      # False - Negation, the not operator turns true to false
# print(not False)     # True
# print(not not True)  # True
# print(not not False) # False


# Exercises day 3

age=25
height=5.10
cmplx_number=1+2j

# base=float(input("Enter base"))
# height=float(input("Enter height"))#input always return a string
# area=0.5*base*height
# print(area)

# a=int(input("Enter side a"))
# b=int(input("Enter side b"))
# c=int(input("Enter side c"))
# perimeter=a+b+c

# print(perimeter)

# print(len('python'))

# print(len('dragon'))

# print('python' is 'dragon')


# print('on' in 'python', 'on' in 'dragon')


# print('jargon' in "I hope this course is not full of jargon.")

# lenghtofword=len('python')
# floatvalue=float(lenghtofword)
# stringvalue=str(lenghtofword)
# print(lenghtofword,floatvalue,stringvalue)
# print(type(stringvalue))

# number=input("Enter a number to check if it is even or not")
# Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
num=int(input("Enter any number: "))
print(num%2)

# floorvalue=7 // 3
# convertedvalue=int(2.7)
# print(floorvalue == convertedvalue)
# print(floorvalue,convertedvalue)

# print(type('10') == type(10))
# print(int(9.8)==10)


# hours=input("Enter hours")
# rate=input("rate per hour")
# earning=int(hours)*int(rate)
# print(earning)

# Write a Python script that displays the following table
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125

for n in range(1,6): #the start and stop, but the stop value will not be included.
    print(n, n**0, n**1, n**2, n**3)