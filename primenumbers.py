# Print the Prime Number from n to m 

#First Way
n=int(input("enter the number:"))

for num in range(2,n+1):
    for i in range(2,num):
        if num%i==0:
            break
        else:
            print(num,end=" ")

#second way 
num=int(input("enter a Number:"))
count=0

for i in range(1,num+1):
    if num%i==0:
        count = count+1

    if count==2:
        print("Prime Number")
    else:
        print("Not prime Number")