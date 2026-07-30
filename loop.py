#For loop

s="sumago"
for char in s:
    print(char)


tup=(1,2,3,4,5)
for j in tup:
    print(j)


data={'name':'sumago infotech','address':'nashik'}
for k,v in data.items():
    print(f"{k}==>{v}")
    


for i in range(1,11):
    print(i)
    


for j in range(1,11,2):
    print(j)

    

for k in range(2,21,2):
    print(k)


    

rows=6
for i in range(1,7):
    for j in range(1,i):
        print("*",end=" ")
    print("  ")




c=1
while c<5:
    print(c)
    c+=1



    
#infinite loop
    
while True:
    print("welcome")
    break

for i in range(10):
    if i == 5:
        continue
    print(i)


for i in range(10):
    if i == 5:
        pass
    print(i)


for i in range(10):
    if i == 5:
        break
    print(i)














    
    
