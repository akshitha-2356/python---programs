# DataTypes Default Size

import sys
a=10
print("integer", sys.getsizeof(a))


b=10.5
print("float",  sys.getsizeof(b))


s="Ravi"
print("string", sys.getsizeof(s))


b=True
print("boolean", sys.getsizeof(b))


c=3+4j
print("complex", sys.getsizeof(c))


lst=[10,20,30]
print("list", sys.getsizeof(lst))


tup=(1,2,3)
print("tuple", sys.getsizeof(tup))


set={10,20,30}
print("set", sys.getsizeof(set))


dict={"name":"lucky","marks":85}
print("dicitonary", sys.getsizeof(set))

# mutliply with 2 without using '*'
# ADDITION METHOD
num=int(input("Enter the value:"))
result = num + num
print(result)

#LOOP METHOD
num=int(input("Enter the value"))
result = 0

for i in range(2):
    result = result + num
    print(result)
