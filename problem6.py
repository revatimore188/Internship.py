# n=int(input())
# fact=3
# for i in range(1,n+1):
#     fact*=i
# print(fact)

# n=int(input())
# for i in range(n,0,-1):
#     print(i,end=" ")


# s=input()
# count=0
# for ch in s.lower():
#     if ch in "a,e,i,o,u":
#         count+=1
# print(count)


# n=int(input())
# for i in range(1,n + 1):
#     print("S" * i)

# n=int(input())
# largest=float('-inf')
# for i in range(n):
#     num=int(input())
#     if num > largest:
#         largest = num
# print(largest)

n=int(input())
for i  in range(1,n+1):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz", end"")
    elif i % 3 == 0:
        print("Fizz",end"")
    elif i % == 0:
        print("Fizz","")