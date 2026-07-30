copies=int(input("available copies :"))
if copies>0:
    print("Book available")
else:
    print("Book not available")


days=int(input("late days :"))
fine= days *5
print("Fine=",fine)


status=input("membership status:")
if status.lower()=="active":
    print("valid member")
else:
    print("invalid member")


borrowed=int(input("borrowed books:"))
if borrowed >=3:
    print("limit exceeted")
else:
    print("can borrow more books")


reserved=input("reserved (yes/no) :")
if reserved.lower()=="yes":
    print("reserved book can be issued")
else:
    print("book not reserved")


approved=input("approved (yes/no): ")
if approved.lower()=="yes":
    print("book issued request approved")

else:
    print("book issued request rejected:")