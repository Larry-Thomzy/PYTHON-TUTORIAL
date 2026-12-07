# NumPy is used to work with arrays. The array object in NumPy is called ndarray

# We can create a NumPy ndarray object by using the array() function

import numpy as np

arr = np.array([1,2,3,4,5])

print(arr)

print(type(arr))

# To create an ndarray, we can pass a list, tuple or any array-like object into the array method, and it will be converted
# into an ndarray:

# Use a tuple to create a NumPy array:

arr2 = np.array((1,2,3,4,5))
print(arr2)

# DIMENSIONS IN ARRAYS
# A dimension in arrays is one level of array depth (nested arrays).

# nested arrays: are arrays that have arrays as their elements.

# creating a 0-D array with value '42'

arr3 = np.array(42)
print(arr3)

# 1-D Arrays
# An array that has 0-D arrays as its elements is called uni-dimensional or 1-D array
# There are the most common and basic array

# creating a 1-D array containing the values 1,2,3,4,5:

arr4 = np.array((1,2,3,4,5))
print(arr4)

# 2-D Arrays
# An Array that has 1-D array as its elements is called a 2-D array.

# These often used to represent matrix or 2nd order tensors
# Create a 2-D array containing two arrays with the values 1,2,3 and 4,5,6:

arr5 = np.array([[1,2,3], [4,5,6]])
print(arr5)

# 3-D Arrays
# An array that has 2-D arrays (matrices) as its elements is called 3-D array
# These are often used to represent a 3rd order tensor.

# Create a 3-D array with 2-D arrays, both containing two arrays with the values 1,2,3 and 4,5,6:
print("----------------------------------------------")

arr6 = np.array([[[1,2,3], [4,5,6]], [[1,2,3], [4,5,6]]])
print(arr6)


# Check Number of Dimensions?
# NumPy Arrays provides the ndim attribute that returns an integer that tells us how many dimansions the array have

a = np.array(42)
b = np.array([1,2,3,4,5])
c = np.array([[1,2,3], [4,5,6]])
d = np.array([[[1,2,3],[4,5,6]], [[1,2,3], [4,5,6]]])
e = np.array([[[[1,2,3],[4,5,6]], [[1,2,3],[4,5,6]]], [[[1,2,3],[4,5,6]], [[1,2,3], [4,5,6]]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)
print(e.ndim)

# Higher Dimensional Arrays
# An array can have any number of dimensions.

# When the array is created, you can define the number of dimensions by using the ndmin argument

arr7 = np.array([1,2,3,4], ndmin=5)

print(arr7)
print('number of dimensions :', arr7.ndim)
