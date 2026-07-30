#Q1
# def add():
#     num1=float(input("enter the first number:"))   
#     num2=float(input("enter the second number:"))
#     result=num1+num2
#     print("sum is",result)

# add()

#Q2
def even():
    num=int(input("enter a number"))
    if num % 2 == 0:
        print(num,"is even")
    else:
        print(num,"is odd")

even()


#Q3
def square():
    num=int(input("enter a number"))
    result = num ** 2
    print("the square of number",result)

square()

#Q4
def greet():
    name = input("enter your name:")
    print("hello",name)

greet()

#Q5
def max_of_two():
    num1=float(input("enter the first number"))
    num2=float(input("enter the second number"))
    if num1 > num2:
        print(num1,"maximum number")
    else:
        print(num2,"maximum number")

max_of_two()


#Intermediate level

# 6. 
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
        result = 1
    for i in range(1, n + 1):
        result *= i

    return result


# 7. 
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count


# 8. 
def reverse_string(s):
    return s[::-1]


# 9. 
def check_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# 10. 
def sum_list(lst):
    return sum(lst)


# 11. 
def find_max(lst):
    if not lst:
        return None
    maximum = lst[0]

    for num in lst:
        if num > maximum:
            maximum = num
    return maximum


# 12. 
def remove_duplicates(lst):
    return list(dict.fromkeys(lst))


# 13. 
def word_count(sentence):
    words = sentence.split()
    return len(words)


# 14. 
def palindrome(s):
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


# 15. 
def common_elements(list1, list2):
    return list(set(list1) & set(list2))


# 16. 
def calculator(a, b, c):
    if c == "+":
        return a + b
    elif c == "-":
        return a - b
    elif c == "*":
        return a * b
    elif c == "/":
        if b == 0:
            return "Cannot divide by zero."
        return a / b
    else:
        return "Invalid operator."


# 17. 
def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = [0, 1]

    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])

    return sequence


# 18. 
def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq


# 19. 
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == n


# 20. 
def sort_dict_by_value(d):
    return dict(sorted(d.items(), key=lambda item: item[1]))


