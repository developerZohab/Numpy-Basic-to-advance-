import numpy as np

x = np.array([[1,2,3,4,5,6]])
y = np.array([[10,11,12,13,14,15]])

z = np.concatenate((x,y),axis = 1) #row contatination
f = np.concatenate((x,y),axis = 0) #column contatination

print("Data 1 :",x)
print("Data 2 :",y)
print()
print("Contatination by column :",z) #append to array(row)
print()
print("Contatination by column :",f) #append to array(column)


print()
v = np.hstack((x,y))
w = np.vstack((x,y))
e = np.dstack((x,y))

print("Horizontal stack :",v) #arranging row as horizontally
print()
print("Vertical stack ",w) #arranging row as vertically
print()
print("Height stack",e)  #arranging row as direction

print()
print("Array Split")
t = np.array([[1,2,3,4,5,6],[6,7,8,9,10,11]]) # spliting of array 
s = np.array_split(t,3)
print()
print(s)
