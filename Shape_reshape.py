import numpy as np

x = np.array([[1,2,3,4,5,6],[1,2,3,4,5,6]])
print(x.shape) # to get number of rows and columns
print(x.reshape(4,3)) # to reshape the array

print("  ")
print("Example 1")
v = np.array([0,2,4,6,8,10], ndmin=4)
print("Dimension :", x.ndim)
print("shape :", v.shape)
print(v.reshape(3,2,1))



