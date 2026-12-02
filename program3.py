#3. Check whether a given number is a perfect number.
n=int(input("Enter number:"))
temp=n
i=1
sum=0
while i<n:
    if n%i==0:
        sum+=i
    i+=1
if temp==sum:
    print("Perfect number")
else:
    print("Not Perfect number")