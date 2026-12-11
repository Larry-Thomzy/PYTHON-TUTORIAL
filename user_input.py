# Input() is a function used to retrieve user input, it reads and collect whatever the user enters

print("Enter your name:")
name = input()

print("Hi",name, "Welcome to Python Training")

# The input() function accepts a string parameter that serves as a prompt 'message to the user'

age = input("Enter your age:") 
print("You are", age, "years old")

# The input() function retrievs values in form of strings, when you need to perform arithmethic values you'll want to convert the datatype

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
result = num1 + num2
print("The sum of both numbers is", result)



name = input("Enter your name: ")
age = int(input("Enter your age: "))
color = input("Enter your favourite color: ")
num = input("Enter your favourite number: ")
animal = input("Enter your favourtite animal: ")

print("Hi", name, "You are going to be", (age+5), "in the next five years")
print("Would you like a ", color,animal, "with", num, "legs")