# List is similar to variables only that they can contain multiple values. OR contain as many variables as you wish

# lists can be iterated over in avery simpler manner. Here is an example on how to build a list

mylist = [] # empty list
print(mylist)
mylist.append(1)
mylist.append(2)
mylist.append(3)
print(mylist)

print(mylist[0])
print(mylist[1])
print(mylist[2])

# Here we are iterating our list using loop

for x in mylist:
    print(x)


# List by accepting its values from user

L = eval(input('Enter a list:'))
print('The first element is ', L[0])
print(L)

# Python lists supports elements of different datatypes

values = [1, True, "Welcome", 3.17, [1,2,3]]
print(values)

# using if-in condition with list
L = [1,2,3,4,5]
if 2 in L:
    print('Your list contain the number 2.')

if 0 not in L:
    print('Your list has no zeroes')


# We can use some basic operators with list

print([7,8] + [3,4,5])
print([7,8] * 3)

# Lists has some inbuilt methods/functions

L = [1,2,3,4,5,6]
# SUM

mysum = sum(L)
print(mysum)

# LEN
mylen = len(L)
print(mylen)

# MIN & MAX
mymin = min(L)
mymax = max(L)
print("The minimum value in the list:", mymin)
print("The maximum value in the list:", mymax)


fruits = ["Coconut","Apple", "Banana", "Cherry", ]
print(min(fruits))
print(max(fruits))

average = sum(L)/len(L)
print("The average of the list values:", average)








