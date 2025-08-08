import numpy as np


print("example 1")
x = np.array([1,2,3,4,5,6,7,68])
print(type(x))
print("data type :",x.dtype)


print("example 2")
l = np.array([1.0,8.9,9.0,6.6])
print(type(l))
print("data type :",l.dtype)

print("example 3")
h = np.array(["a","b","c","c"])
print(type(h))
print("data type :",h.dtype)


print("example 4")
t = np.array(["a","b","c",1,2,4,5,6,7,8])
print(type(t))
print("data type :",t.dtype)



print("example 5")
p = np.array([1,2,3,4,5,6,7,68], dtype = "c") #complex
print("data type :",x.dtype)
print(p)