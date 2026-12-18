# OPERATORS ARE SYMBOLS USED TO PERFORM OPERATIONS
# PYTHON SUPPORTS THREE TYPES OF OPERATORS

# ASSIGNMENT OPERATORS
# BASIC/ARITHMETIC OPERATORS
# COMPARISON OPERATORS
# LOGICAL OPERATORS
# IDENTITY OPERATORS



# ASSIGNMENT OPERATORS ARE USED TO ASSIGN VALUES TO VARIABLES

# 1. EQUAL SIGN '='
# 2. PLUS EQUAL SIGN '+='
# 3. MINUS EQUAL SIGN '-='
# 4. MULTIPLY EQUAL SIGN '*='
# 5. DIVIDE EQUAL SIGN '/='
# 6. MODULUS EQUAL SIGN '%='



# BASIC OPERATORS ALSO KNOWN AS ARITHMETIC OPERATORS ARE USED TO PERFORM ARITHMETIC OPERATIONS AS THE NAME IMPLIES

# (+) ADDITION
# (-) SUBTRACTION
# (*) MULTIPLICATION
# (/) DIVISION
# (%) MODULUS
# (**) EXPONENTIAL

# COMPARISON OPERATORS ARE USED IN COMPARING VALUES

# ( == ) EQUALS TO
# ( != ) NOT EQUALS TO
# ( > ) GREATER THAN
# ( < ) LESS THAN
# ( >= ) GREATER THAN OR EQUALS TO
# ( <= ) LESS THAN OR EQUALS TO

# LOGICAL OPERATORS ARE USED TO CHAIN COMPARISON OPERATIONS
# AND
# OR
# NOT

# IDENTITY OPERATORS ARE USED TO CHECK WHETHER TWO VARIABLES POINT TO THE SAME OBJECT MEMORY
# IS
# IS NOT

a = 2 # here i assign the value 2 to the variable a
print(a)

a += 1 # same as a = a + 1, here 1 is added  the previous value of a and the result gets re-assigned
print(a)

a -= 1 # same as a = a - 1
print(a)

a *= 5 # same as a = a * 5
print(a)

a /= 2 # same as a = a / 2
print(a)

a %= 2 # same as a = a % 2
print(a)

a **= 2 # same as a = a ** 2
print(a)

# BASIC OPERATORS

a = 5
b = 4

c = a + b
print(c)
print(a + b)

c = a - b
print(c)

c = a * b
print(c)

c = a / b
print(c)

c = a % b
print(c)

c = a ** b
print(c)

# COMPARISON OPERATORS

x = 10
y = 5
name = "Larry"

result = x == y
print(result)

result = name == "Larry"
print(result)

result = x != y
print(result)
print(x != y)


print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


hasTicket = True
age = 18

print("-----------------")
entry = hasTicket and age >= 18
print(entry)

print("-----------------")
hasPetrol = True
hasElectricCurrent = False

canDrive = hasPetrol or hasElectricCurrent
print(canDrive)

print("-----------------")
print(not (hasTicket and age >= 18))



print("-----------------")
a = 2
b = 2

name = "Larry"
myname = "Larry"

print(a == b)
print(a is b)

print("-----------------")

print(name == myname)
print(name is myname)


print("-----------------")

fruits = ["apple", "banana", "cherry"]
myfruit = ["apple", "banana", "cherry"]

print(fruits == myfruit)
print(fruits is myfruit)
