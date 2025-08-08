import numpy as np

print("example 1")
arr_rand =np.random.rand(4) #to print random array with random numbers between 0 and 1
print(arr_rand)


##random
print("example 2 ")
arr_rand1 =np.random.rand(2,3) 
print(arr_rand1)


print("example 3")
arr_randn =np.random.randn(2,3) #to print random array with random numbers close to 0
print(arr_randn)

print("example 4")
arr_ranf =np.random.ranf(2) #to print random array with random numbers close to [0.0,1.0)
print(arr_randn)


print("example 5")
arr_randint =np.random.randint(2,10,5) #to print random array with random numbers(min,max,total_values)
print(arr_randint)

