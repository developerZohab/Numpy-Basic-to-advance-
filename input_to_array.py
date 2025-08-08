import numpy as np
l = []

for i in range(1,5):
    f = input("Enter something")
    l.append(f)

arr = np.array(l)

print(arr)
print("Number of dimensions:", arr.ndim) #Dimension od array
