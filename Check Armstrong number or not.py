sum=0
n=input("Enter a number: ")
for i in range(0,len(n)):
    x=(int(n[i]))**(len(n))
    sum=sum+x
if sum==int(n):
    print(n,"is an Armstrong Number")
else:
    print(n,"is not an Armstrong Number")