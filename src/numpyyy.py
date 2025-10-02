import numpy as np

# List Vs numpy
"""
print(np.__version__)

my_list = [1, 2, 3, 4]
my_list = my_list * 2
print(my_list)

array = np.array([1, 2, 3, 4])
print(type(array))
print(array * 2)

"""


# Creating multidimensional array using numpy

"""
arr = np.array([[1,2,3,4],
                [5,6,7,8]])

print(arr.ndim)  #dimension
print(arr.shape)  #tuple of integers (depth, # of rows and # of columns)
print(arr[0,0])

number = arr[0,0] + arr[1,2]   # can try for string
print(number)

"""

# Slicing using numpy

"""

array = np.array( [[1,2,3,4],
                   [5,6,7,8],
                   [9,10,11,12],
                   [13,14,15,16]] )

#array[start:end:step]

print(array[1:4])
print()
print(array[0:4:2])
print()
print(array[:,2])
print(array[:,-2])
print(array[:, 0:3 ])
print(array[:, 1::2])
print(array[0:2, 0])
print(array[0:2,0:2])
print(array[2:, 2:])

"""

# Scalar arithmatic