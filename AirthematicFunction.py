import numpy as np

x = np.array([1,2,3,4,5,6,7,8])


print(np.min(x)) # to get min 
print(np.max(x)) # to get max
print(np.argmin(x)) # to get position of min value
print(np.argmax(x)) # to get position f max value
print(np.sqrt(x)) # to sqare of array
print(np.cumsum(x)) # the first number is same but add th e number with next number


print("  ")
print("Example : 1")
y = np.array([0,1/2,3/4,1]) 
print(np.sin(y)) # to get sin
print(np.cos(y)) # to get cos 

print("  ")
print("Example : 2")
d = np.array([[1,2,3,4],[5,0,1,4]])
print(np.max(d,axis=0)) # to get max from row
print(np.max(d,axis=1)) # to get max from column
