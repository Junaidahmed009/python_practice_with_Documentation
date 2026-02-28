# # In Python we have lots of built-in functions. Built-in functions are globally available for your use that mean you can make use of the built-in functions without importing or configuring. Some of the most commonly used Python built-in functions are the following: print(), len(), type(), int(), float(), str(), input(), list(), dict(), min(), max(), sum(), sorted(), open(), file(), help(), and dir().
# and other we can check from pyton documentation

# # performing small functions in shell
# linux:~ Python3
# >>> print("hello world")#prints the words in semi colon
# hello world
# >>> len("hello world")#length which usually starts from 1
# 11
# >>> str(10)# converts number to string
# '10'
# >>> int("12")# string to number
# 12
# >>> input('Enter your name') # it takes input
# Enter your nameali
# 'ali'
# >>> exit
# Use exit() or Ctrl-D (i.e. EOF) to exit

# # we can also use help(str) so that we can get reserved keywords in python which we cannot use while creating vaiables.

# >>> help('keywords')

# Here is a list of the Python keywords.  Enter any keyword to get more help.

# False               class               from                or
# None                continue            global              pass
# True                def                 if                  raise
# and                 del                 import              return
# as                  elif                in                  try
# assert              else                is                  while
# async               except              lambda              with
# await               finally             nonlocal            yield
# break               for                 not 



print(min(20,40,10)) #gives min value
print(max(20,10,34,54)) #gives max value
print(max([20,10,34,54])) #takes list as argument and return maximu number
print(sum([20,10,34,54]))# takes list as argument and retuerns sum

# Variables store data in computer memory.when naming variables we have some spicific rules we have to follow

# 1: A variable can have a short name (like x, y, z), but a more descriptive name (firstname, lastname, age, country) is highly recommended.
# 2: A variable name must start with a letter or the underscore character
# 3: A variable name cannot start with a number
# 4: A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
# 5: Variable names are case-sensitive (firstname, Firstname, FirstName and FIRSTNAME) are different variables)

firstname="ali"
_if="if we want to use reserve word as variable but"
# if="heelo" it gives runtime error 
year_2026="28feb"
# last-name="error we cannot use - in variables name"

print(firstname,year_2026,_if)

# Variable declaration
# The equal sign is an assignment operator. Assigning means storing data in the variable. The equal sign in Python is not equality as in Mathematics.

city = 'lahore'
age = 25
is_married = False
skills = ['Docker', 'kubernetes', 'AWs', 'ci/cd']
person_info = {
   'firstname':'junaid',
   'lastname':'ahmed',
   'country':'pakistan',
   'city':'lahore'
   }

# print function can take multiple arguments and variables
print(city,age,is_married)
print(len(skills))
print(skills[3])

#getting input and saving into variables

name=input("Enter your name please")
age=input("enter your age")

print(name,age)

#converting numbers and strings
# Casting: Converting one data type to another data type. We use int(), float(), str(), list, set When we do arithmetic operations string numbers should be first converted to int or float otherwise it will return an error. If we concatenate a number with a string, the number should be first converted to a string. We will talk about concatenation in String section.

# int to float 
num_int=10
num_float=float(num_int)
print(num_float)

# float to int
gravity=10.1
print(int(gravity))

# str to int or float 
num_str='10.6'
floatnumber=float(num_str) #convert the string to float first
intnumber=int(floatnumber) # then convert to int

print(intnumber)

#string to list
first_name = 'ali'
first_name_to_list = list(first_name)
print(first_name_to_list) 