n=int(input("Enter the number: "))

sum=0
for i in range(1,n+1):
        sum= sum+i
        i=i+1

print(sum)

#sum of n negative numbers
n=int(input("Enter the number: "))

sum=0
for i in range(n-1,-1):
        sum=sum-i
        i=i-1
print(sum)