# Variable is a container used to hold data

# Python supports two types of numbers - 
# integers(whole numbers) and floating point numbers(decimals).

# INTEGER
myint = 7
print(myint)

# FLOAT
myfloat = 7.0
print(myfloat)

# converting Int to Float
floatnum = float(26)
print(floatnum)

 
# STRINGS
 
# strings are defined either with a single quote or a double quotes.

mystring = 'hello'
print(mystring)

stringtwo = "Hello"
print(stringtwo)


# The difference between the two is that using double quotes makes it easy to include apostrophes (whereas these would terminate the string if using single quotes)

string3 = "Don't worry about apostrophes"
print(string3)
# Simple operators can be executed on numbers and strings:

one = 1
two = 2
three = one + two
print(three)

fname = "Larry"
lname = "Thomzy"
fullname = fname + " " +  lname
print(fullname)

# Assignments can be done on more than one variable simultaenously on the same line like thos

a,b = 3,4
print(a)
print(b)
print(a + b)
print(a,b)

# NOTE: Mixing operators between numbers and strings is not supported 


# BOOLEAN
# Boolean are true or false values

age = 25
is_hot = True
is_cold = False
is_adult = age >= 18

# List
# list is a variable containing multiple values

names = ["Godswill","Gabriel", "Bruno", "Abisoye"]

print(names)

# Tuple 
# Tuple is similar to list but they are immutable

balls = ("football", "basketball", "volleyball")
print(balls)

# SET
# sets are unordered sequences
# similar to list but unordered

courses = {"WEb Development","Cyber-Security", "Data Analysis", "UI/UX Design"}

print(courses)

# Dictionary
# Dictionary stores values in key-value pairs

person = {
    "name": "Larry",
    "age": 22,
    "married": False,
    "rich": True,
    "hobbies": ["coding","boxing", "gaming"]
}
print(person)

# type() tells us the datatype of a specified variable

print(type(myint))
print(type(myfloat))
print(type(mystring))
print(type(names))
print(type(is_adult))
print(type(balls))
print(type(courses))
print(type(person))

# There are just a couple of rules to follow when naming your variables.

# Variable names can contain letters, numbers, and the underscore.
# variable names cannot contain spaces
# variable names cannot start with A NUMBER
# Case matters- for instance, temp and TEMP are different.
# Using descriptive names as your variables makes your program more understandable.



