import numpy as np

x = np.array([["Ali","Ahmad","Zohaib"],["Mussa","Kashiyan","Hisham"]])
y = x.copy()
z = x.view()
x[0,1] = "Juniad"
print("Orignal data ", x)
print()
print("Copy data ", y) #it contain it`s own data
print()
print("View data: ", z) #it`s doen`t contain it`s own data and change according to orignal dataset`



print()
for i,k in np.ndenumerate(x):
       print(i,k)
