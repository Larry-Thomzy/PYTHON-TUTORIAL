# Conditional Statements
# IF statments
# We learnt earlier about comparison opersators which we'll be using together with if statments
# if statments comes in handy during decision making, validation etc.

# We make use of the 'if' keyword  to write/define an if statement

a = 10
b = 5

if a > b:
    print("A is greater than B")

score = 72
if score >= 70:
    print("Pass")


number = int(input("Enter a number: "))
if number % 2 == 0:
    print("You entered ", number)
    print("Its an Even number")
    print("Its not an odd number")
print("Thank you")

# Indentation is a whitespace at the beginning of a line, used to define a code block
    
status = number % 2 == 0
print(status)

# Else keyword: this used to execute statments if the condition returns false

a = 10
b = 15

if a > b:
    print("A is greeater than B")
else:
    print("B is greater than A")

# Elif, it is used when we have multiple options

score = int(input("Enter your score"))
if score >= 70:
    print("A")
elif score >= 60:
    print("B")
elif score >= 50:
    print("C")
elif score >= 40:
    print("D")
else:
    print("E")

age = 16
if age < 13:
  print("You are a child")
elif age < 20:
  print("You are a teenager")
elif age < 65:
  print("You are an adult")
elif age >= 65:
  print("You are a senior")


username = "Larry"
password = "mypass123"

myusername = input("Enter your username: ")
mypass = input("Enter your password: ")

if myusername == username and mypass == password:
   print("Login Successful")
elif  myusername == username and not (mypass == password):
   print("incorrect Password")
elif not (myusername == username):
   print("Invalid Username")
else:
   print("Something went wrong")