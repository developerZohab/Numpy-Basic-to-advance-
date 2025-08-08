import numpy as np

f = np.array(["Ali", "Mussa","Vali","Yar","Maji","Ali","Junaid"])
b = np.where(f =="Junaid")
print(b)

print()
g = np.array([1,2,32,69,7,9,99])
d = np.searchsorted(f,"Sahar") # to get the index where it will fixed
l = np.searchsorted(g,50)
print("index : ",f,d)
print()
print("index :", g,l)

print("sort")
j = np.sort(f)
r = np.sort(g)
print("Sorted array : ",j)
print(r)