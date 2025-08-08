import numpy as np

x = np.array([1,2,3,4,1,2,9,3,5,4,4,6,7,7,7,8,9])
np.random.shuffle(x)# shuffle the array element
print(x)
print()

g = np.array([1,2,3,5,4,5,6,2,1,3,4,9])
print("unique :", np.unique(g,return_index=True, return_counts= True)) # get count as well as index of element in array

print()
print("Resize")
z = np.resize(g,(4,3)) #resize the array
print(z)
print()
print(z)
print("Flatten by K",z.flatten(order ="K"))
print("Flatten by F",z.flatten(order ="F"))
print("Flatten by C",z.flatten(order ="C"))
print("Reval : " ,np.ravel( z, order="f"))
