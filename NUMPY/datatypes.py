
# ============================================================
# NUMPY DATA TYPES
# ============================================================
#
# 1. DATA TYPES IN PYTHON
#
# Data types define the kind of value a variable can store.
#
# Python has the following common data types:
#
# STRING (str):
# Used to represent text. Strings are enclosed in quotes.
# Example: "ABCD", "Larry"
#
# INTEGER (int):
# Used to represent whole numbers, including negative numbers.
# Example: 10, -5, 100
#
# FLOAT (float):
# Used to represent decimal or real numbers.
# Example: 1.2, 42.42, -3.5
#
# BOOLEAN (bool):
# Used to represent True or False values.
# Example: True, False
#
# COMPLEX (complex):
# Used to represent complex numbers containing real and
# imaginary parts. Python uses j for the imaginary part.
# Example: 1.0 + 2.0j, 1.5 + 2.5j
#
# ============================================================
# 2. DATA TYPES IN NUMPY
# ============================================================
#
# NumPy has additional data types and uses specific characters
# to represent them.
#
# i  - Integer
# b  - Boolean
# u  - Unsigned integer (non-negative integers)
# f  - Floating-point number
# c  - Complex floating-point number
# m  - Timedelta (difference between dates or times)
# M  - Datetime (date and time values)
# O  - Object
# S  - Byte string
# U  - Unicode string
# V  - Fixed-size memory block (void)
#
# These characters can be used when specifying data types.
#
# ============================================================
# 3. CHECKING THE DATA TYPE OF AN ARRAY
# ============================================================
#
# Every NumPy array has a property called dtype.
#
# The dtype property tells us the data type NumPy uses
# to store the elements of an array.
#
# Example 1: Checking the data type of an integer array.

import numpy as np

arr = np.array([1, 2, 3, 4])

print("Integer array:", arr)
print("Data type:", arr.dtype)

# Expected output:
# Integer array: [1 2 3 4]
# Data type: int64
#
# Note: The exact integer size can depend on the platform.
#
# ------------------------------------------------------------
# Example 2: Checking the data type of a string array.
# ------------------------------------------------------------

arr = np.array(["apple", "banana", "cherry"])

print("String array:", arr)
print("Data type:", arr.dtype)

# Expected output:
# String array: ['apple' 'banana' 'cherry']
# Data type: <U6
#
# <U6 means NumPy is storing Unicode strings with a maximum
# width of 6 characters per element.
#
# ============================================================
# 4. CREATING ARRAYS WITH A DEFINED DATA TYPE
# ============================================================
#
# When creating an array, we can specify its data type
# using the dtype parameter inside np.array().
#
# This allows us to control how NumPy stores array elements.
#
# Example 1: Creating an array with a string data type.

arr = np.array([1, 2, 3, 4], dtype="S")

print("String array:", arr)
print("Data type:", arr.dtype)

# Expected output:
# [b'1' b'2' b'3' b'4']
# |S1
#
# The values are converted into byte strings.
#
# ------------------------------------------------------------
# Example 2: Creating an array with a 4-byte integer type.
# ------------------------------------------------------------

arr = np.array([1, 2, 3, 4], dtype="i4")

print("Integer array:", arr)
print("Data type:", arr.dtype)

# Expected output:
# [1 2 3 4]
# int32
#
# i4 specifies a 4-byte (32-bit) integer.
#
# ------------------------------------------------------------
# Example 3: Creating an array with a float data type.
# ------------------------------------------------------------

prices = np.array([1500, 2500, 3500], dtype=np.float64)

print("Product prices:", prices)
print("Data type:", prices.dtype)

# Expected output:
# [1500. 2500. 3500.]
# float64
#
# ============================================================
# 5. WHAT IF A VALUE CANNOT BE CONVERTED?
# ============================================================
#
# NumPy raises a ValueError when a value cannot be converted
# into the requested data type.
#
# For example, the letter "a" cannot be converted into
# an integer.
#
# Example:

# Uncomment the following lines to see the error:
#
# arr = np.array(["a", "2", "3"], dtype="i")
#
# print(arr)
#
# Expected result:
# ValueError
#
# WHY?
# Because "a" is not a valid integer value.
# NumPy cannot convert it into an integer.
#
# ============================================================
# 6. CONVERTING THE DATA TYPE OF AN EXISTING ARRAY
# ============================================================
#
# We can change the data type of an existing NumPy array
# using the astype() method.
#
# The astype() method creates a COPY of the original array
# with the requested data type.
#
# The original array remains unchanged.
#
# We can specify the new data type using:
#
# - A character such as "i" or "f".
# - A NumPy data type such as np.float64.
# - A Python data type such as int, float or bool.
#
# ------------------------------------------------------------
# Example 1: Converting float values into integers using "i".
# ------------------------------------------------------------

arr = np.array([1.1, 2.1, 3.1])

newarr = arr.astype("i")

print("Original array:", arr)
print("Converted array:", newarr)
print("New data type:", newarr.dtype)

# Expected output:
# Original array: [1.1 2.1 3.1]
# Converted array: [1 2 3]
# New data type: int32
#
# IMPORTANT:
# Converting a float to an integer removes the decimal part.
# It does not round the number to the nearest integer.
#
# ------------------------------------------------------------
# Example 2: Converting float values into integers using int.
# ------------------------------------------------------------

arr = np.array([1.1, 2.1, 3.1])

newarr = arr.astype(int)

print("Original array:", arr)
print("Converted array:", newarr)
print("New data type:", newarr.dtype)

# Expected output:
# Original array: [1.1 2.1 3.1]
# Converted array: [1 2 3]
# New data type: int64 (on typical 64-bit systems)
#
# ------------------------------------------------------------
# Example 3: Converting integer values into booleans.
# ------------------------------------------------------------

arr = np.array([1, 0, 3])

newarr = arr.astype(bool)

print("Original array:", arr)
print("Converted array:", newarr)
print("New data type:", newarr.dtype)

# Expected output:
# Original array: [1 0 3]
# Converted array: [ True False  True]
# New data type: bool
#
# IMPORTANT:
# In Python and NumPy:
# 0 becomes False.
# Any non-zero number becomes True.
#
# ============================================================
# END OF NUMPY DATA TYPES
# ============================================================
