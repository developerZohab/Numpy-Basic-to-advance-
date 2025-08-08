import numpy as np

e = np.array([1,2,3,0,4,5,6,8,9,])
g = np.insert(e ,7,10)
print(g)


s = np.array([[1, 2, 3, 5], [6, 7, 8, 9]])
column_to_add = np.array([[4], [5]])  # Only use 2 elements to match 2 rows
j = np.append(s, column_to_add, axis=1)
print("Appended data:", j)


print()
h = np.array([["Ali","Ahmad","Zohaib"],["Mussa","Kashiyan","Hisham"]])
p = np.insert(h ,4 ,"Yaman")
print("Data after insertion : ",p)
print()
q = np.append(h,"Kami")
print("Append data :", q)

w = np.delete(h,3)
print("Array after deleting element :",w)