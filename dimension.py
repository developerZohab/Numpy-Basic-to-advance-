import numpy as np

x = [[1,3,4,5,6,7],[1,2,3,4,5,7]]
i = np.array(x)
print(i)
print("Dimension :",i.ndim)


k = np.array([1, 3, 4, 5, 6, 7], ndmin=10)

print(k)
print("Dimension:", k.ndim)


#creating different types of array
arr_zero = np.zeros(5)
arr_zero