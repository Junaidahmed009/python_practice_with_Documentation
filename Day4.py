# Strings
# Text is a string data type. Any data type written as text is a string. Any data under single, double or triple quote are strings. There are different string methods and built-in functions to deal with string data types. To check the length of a string use the len() method.

letter='p'
print(letter)
print(type(letter))
greeting = 'Hello, World!'  # String could be made using a single or double quote,"Hello, World!"
print(len(greeting))    


# multiple string we can do that by ''' or """

multiple_string=''' hi my name is junaid.
i am practicing python for 30 days.
i hope that i will complete challanges.'''
print(multiple_string)

# string concatination
first_name="junaid"
last_name="ahmed"

total=first_name+last_name
print(total)
print("hello")

#Escape sequences in strings

# \n: new line
# \t: Tab means(8 spaces)
# \\: Back slash
# \': Single quote (')
# \": Double quote (")

print('Hello my name is junaid.\nand i am preparing for devops')
print('devops \t javascript')
print('hi how are you\\')
print('hi i am from pakistan\'')
print('How are you\"')

#string formatting

# %s - String (or any object with a string representation, like numbers)
# %d - Integers
# %f - Floating point numbers
# "%.number of digitsf" - Floating point numbers with fixed precision
    
first_name = 'junaid'
last_name = 'ahmed'
language = 'Python'

formatted_string='I am %s %s. I teach %s' %(first_name,last_name,language)
print(formatted_string)
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area) 
print(formated_string)

python_libraries = ['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']
formattted_string = 'The following are python libraries:%s'%(python_libraries)
print(formattted_string)

# New Style String Formatting (str.format)
# This format was introduced in Python version 3.

first_name = 'junaid'
last_name = 'ahmed'
language = 'Python'
new_string='I am {} {}. I learn {}'.format(first_name,last_name,language)
print(new_string)

# a = 4
# b = 3

# print('{} + {} = {}'.format(a, b, a + b))
# print('{} - {} = {}'.format(a, b, a - b))
# print('{} * {} = {}'.format(a, b, a * b))
# print('{} / {} = {:.2f}'.format(a, b, a / b)) # limits it to two digits after decimal
# print('{} % {} = {}'.format(a, b, a % b))
# print('{} // {} = {}'.format(a, b, a // b))
# print('{} ** {} = {}'.format(a, b, a ** b))

#String Interpolation / f-Strings (Python 3.6+)

a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'hello my name is junaid.my age is {a+b} and {a},{b}')
print(f'{a} / {b} = {a / b:.2f}')


# Python Strings as Sequences of Characters

# Unpacking Characters

language="pyhton"
a,b,c,d,e,f=language

print(a,b,c,d,e,f)

#Accessing characters by index

print(language[0],language[3])

#if we want to start from right end we can use negative indexing. -1 is the last index.

print(language[-6]) #output p

#slicing python string

# the Slicing format 
#  string[start : stop : step]
print(language[0:3]) #not the last index was included
print(language[-3:]) #last three


#reversing string

greeting="hello g"
print(greeting[::-1])# start empty,stop empty,step -1 means start from last then goes on
#g olleh
print(greeting[::1]) #  start empty,stop empty,step 1 means start from start string then goes on
# print(greeting[::0]) # we are telling step not index,, so this will give error bcz we are not telling how much steps t move.

#skipping characters
print(language[0:6:2])  # start from index 0 then end on 6 which (remember last index not included totoal is 5) then printing from index 0 then move 2 step forward and then print others.

#string methods

#captilize => make first character capital of each string

challenge = 'thirty days of python'
print(challenge.capitalize()) # 'Thirty days of python'

#count
# Counts how many time any word repeats in string 

challenge = 'thirty days of python'
print(challenge.count('y')) # 3
print(challenge.count('y', 7, 14)) # 1, 
print(challenge.count('th')) # 2`

#endswith(): Checks if a string ends with a specified ending
challenge = 'thirty days of python'
print(challenge.endswith('on'))   # True
print(challenge.endswith('tion')) # False

# expandtabs(): Replaces tab character with spaces, default tab size is 8. It takes tab size argument
challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(10)) # 'thirty    days      of        python'

# startswith(): Checks if String Starts with the Specified String
#swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase characters
# title(): Returns a title cased string
challenge = 'thirty days of python'
print(challenge.title()) # Thirty Days Of Python

#split(): Splits the string, using given string or space as a separator
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']

#replace(): Replaces substring with a given string
challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'

# join(): Returns a concatenated string
# Their are other types of string types study from internet