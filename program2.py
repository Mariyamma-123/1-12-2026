#2. Check whether a given number is an Armstrong number.
n=int(input("enter number:"))
temp=n
i=1
rev=0
while i<=n:
    d=n%10#153
    rev=rev+d**3
    n=n//10
i+=1
if temp==rev:
    print("Armstrong number")
else:
    print("Not a armstrong number")




