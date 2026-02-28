# Data types and symbols in python


print("Hello world")
print(2 + 3)   # addition(+)
print(3 - 1)   # subtraction(-)
print(2 * 3)   # multiplication(*)
print(3 + 2)   # addition(+)
print(3 - 2)   # subtraction(-)
print(3 * 2)   # multiplication(*)
print(3 / 2)   # division(/)
print(3 ** 2)  # exponential(**)
print(3 % 2)   # modulus(%)
print(3 // 2) 
print("Hello world")

print(type(10)) #int
print(type(3.14)) #float
print(type(3+4j)) #complex => complex function consists of usually a real part and imaginary part.
print(type('Ali')) #string
print(type([1,2,3])) #list =>allows duplicate/mutable(means we can change things inside after creation)
print(type({'name': 'Asabeneh'}))  # Dictionary => dosent allow duplicate keys/mutable but keys are not duplicated
print(type((9.8, 3.14, 2.7))) # Tuple => allows duplicate/immutable 
print(type({1,2,32,24})) #set => no duplicates/mutablle
print(type(zip([1,2],[3,4])))