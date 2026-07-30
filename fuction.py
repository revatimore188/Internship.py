# non parameterized fuction

# def Student():
#     name='Revati'
#     age=18
#     print(f"name is {name}")
#     print(f"age is {age}")

# Student()  #fun call


# #parameterized fuction

# def Student(name,age):
#     print(f"name is {name}")
#     print(f"age is {age}")

# Student('Ram',17)


#positinal



#keyword

# Student(age=20,name='John')

#default

# def Student(name,age=17):
#     print(f"name is {name}")
#     print(f"age is {age}")

# Student('Aman')

# #variable lenght
# def Number(*args):
#     for i in args:
#         print(i)

# #Number(1,2,3,4,5,6,7,8,9,10)
# Number('apple','kiwi','200','true')


# def Information(name,*args):
#     print("name is",name)
#     for i in args:
#         print(i)

# Information("arrav",34,45,67,89,98)


    
# def sum(*args):
    
#     total=0
#     for i in args:
#         total+=i
#     print("total is",total)

# sum(1,2,3,4,5,6,7,8,9,10)
    
# #keyword variable lenght
# def Student(name,**kwargs):
#     print("name is",name)
#     for k,v in kwargs.items():
#         print(f"{k}==> {v}")

# Student(name='John',sub1=45,sub2=89,sub3=68,sub4=78)


#lambda
add = lambda a,b:a+b
print(add(20,80))

compare = lambda a,b: a if a>b else b
print(compare(20,80))


n=int(input("enter number : "))
check=lambda x:"even" if x%2==0 else "odd"
print(check(n))

#filter
l=[1,2,3,4,5,6,7,8,9,10]
even=lambda x: x%2==0
even_list=list(filter(even,l))
print(even_list)


#map
l=[1,2,3,4,5,6,7,8,9,10]
sqr=lambda a:a**2
sqr_list=list(map(sqr,l))
print(sqr_list)

#reduce
from functools import reduce
add=lambda a,b:a+b
total=reduce(add,l)
print(total)