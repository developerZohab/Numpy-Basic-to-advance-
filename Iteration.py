import numpy as np

x = np.array([[[1,2,3,4,6,5],[7,8,9,0,1,2]]])
print(x)
print( )
print("Dimension:" ,x.ndim)
print( )

for i in x:  #iteration using for loop again and again
    for k in i:
        for c in k:
            print(c)
       

print( )
for i in np.nditer(x):   #iteration using .nditer in one loop
    print("Iteration using np.nditer",i)


print( )
for i,k in np.ndenumerate(x): 
    print("Indexing : ",i,k)