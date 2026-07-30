#1. 
i = 1
while i <= 10:
    print(i)
    i += 1

#2. 
i = 2
while i <= 50:
    print(i)
    i += 2


#3. 
i = 1
while i <= 50:
    print(i)
    i += 2


#4. 
i = 1
total = 0
while i <= 10:
    total += i
    i += 1

print("Sum =", total)


#5.
num = int(input("Enter a number: "))
i = 1
while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1


#6. 
num = int(input("Enter a number: "))
count = 0
while num > 0:
    count += 1
    num //= 10

print("Number of digits:", count)


#7.
num = int(input("Enter a number: "))
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed number:", reverse)



#8. 
num = int(input("Enter a number: "))
fact = 1
i = 1
while i <= num:
    fact *= i
    i += 1

print("Factorial =", fact)

#ntermediate Level 
#1.
i = 1
while i <= 10:
    if i == 6:
        break
    print(i)
    i += 1



#2.
i = 1
while i <= 10:
    if i == 5:
        i += 1
        continue

    print(i)
    i += 1



#3. 
i = 1
while i <= 20:
    if i % 2 == 0:
        i += 1
        continue

    print(i)
    i += 1



#4. 
numbers = [10, 20, 30, 40, 50]
target = 30
i = 0
while i < len(numbers):
    if numbers[i] == target:
        print("Found at index", i)
        break
    i += 1



#5. 
while True:
    text = input("Enter 'exit' to stop: ")

    if text == "exit":
        break

    print("You entered:", text)



#6.
i = 1
while i <= 10:
    if i % 3 == 0:
        pass
    else:
        print(i)
    i += 1


#7. 
password = ""
while password != "python123":
    password = input("Enter password: ")

print("Access Granted")



#8. 
count = 0
while True:
    num = int(input("Enter a number (0 to stop): "))

    if num == 0:
        break
    count += 1

print("Total numbers entered:", count)



#9. 
balance = 10000
while True:
    print("\n1. Check Balance")
    print("2. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance =", balance)

    elif choice == 2:
        print("Thank You")
        break

    else:
        print("Invalid Choice")




#10. 
i = 1
while i <= 10:

    if i == 3:
        i += 1
        continue     

    if i == 6:
        pass          

    if i == 9:
        break         

    print(i)
    i += 1

