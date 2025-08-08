import numpy as np
#creating different types of array
arr_zero = np.zeros((5,4,1))
print(arr_zero)
print("Dimemsion : ",arr_zero.ndim)

arr_ones = np.ones((5))
print(arr_ones)
print("Dimemsion : ",arr_ones.ndim)


arr_emp = np.empty(3) #empty contain previous array data
print(arr_emp)
print(arr_emp.ndim)

arr_arange = np.arange(4) #arrange
print(arr_arange)

arr_diagonal = np.eye(4) #diagonal
print(arr_diagonal)


arr_diagonal1 = np.eye(3,5) #diagonal
print(arr_diagonal1)


arr_linespace = np.linspace(0,10,num=5) #dive the number into equal parts
print(arr_linespace)
