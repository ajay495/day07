count=0
i=0
while i<=100:
    print(i)
    i+=1
    count+=i    
print("addition is :",count)

#find first number divisible by 7
for i in range (1,100):
    if i%7==0:
        print(i)
        continue

#skip even number
for i in range (1,100):
    if i%2==1:
        print(i)
        continue

