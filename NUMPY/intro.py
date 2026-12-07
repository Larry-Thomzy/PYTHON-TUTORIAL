# NUMPY
# NumPy is a Python library

# NumPy is used for working with arrays.
# NumPy is short for "Numerical Python".

# First we need to install Numpy Library
# to make use of it

# Head to your terminal and run: pip install numpy
# Once Numpy is installed, import it in your applications by adding the import keywprd:

import numpy

arr = numpy.array([1,2,3,4,5])

print(arr)

# NumPy is usually imported under the np alias.

import numpy as np

arr = np.array([1,2,3,4,5,6])
print(arr)


# Checking numpy version
# The version string is stored under __version__ attribute.

# Example
print(np.__version__)
