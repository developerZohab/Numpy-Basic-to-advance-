import numpy as np

x = np.array([1,2,3,4,5,6,7])
y = np.array([1,2,3,4,5,6,7])

Total = x+y #Total = np.add(x,y)
Add = x + 3
subt = x - 3
Mult = x * 3
Div = x / 3
Mod = x % 3
Pow = x ** 3
Reve = 1 / x

print("Total :",Total)
print("Add ;",Add)
print("subtract :",subt)
print("Multiplication :", Mult)
print("Divide :", Div)
print("Modules :",Mod)
print("Power :",Pow)
print("Reverse :", Reve)

print("Example  2")
a = np.array([[1,2,3,4,5,6],[2,3,2,4,5,6]])
s = np.array([[1,3,4,5,6,7],[3,5,6,7,8,2]])

T1 = np.add(a,s)
print(T1)
