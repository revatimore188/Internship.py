#list
#1. 
my_list = [10, 20, 30, 40, 50]
print("Third element:", my_list[2])
print("Length:", len(my_list))

if len(my_list) == 0:
    print("List is empty")
else:
    print("List is not empty")


#2. 
y_list = [10, 20, 30, 40, 50]
y_list[1] = 200
print("After change:", y_list)
y_list.append(600)
print("After append:", y_list)
y_list.insert(2, 300)
print("After insert:", y_list)
y_list.remove(600)
print("After removing 600:", y_list)
y_list.pop(0)
print("After removing index 0:", y_list)


#3.
my_list = [10, 20, 30, 40, 50]
total = sum(my_list)
average = total / len(my_list)
print("Sum:", total)
print("Average:", average)



#4. 
numbers = [8, 2, 15, 1, 9]
print("Largest:", max(numbers))
print("Smallest:", min(numbers))


#5. 
sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis']
count = sports.count('Football')
print("Football appears", count, "times")


#6. 
list_a = [1, 2]
list_b = [3, 4]
combined = list_a + list_b
print(combined)


#7.
list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
list1[2][2].append(7000)
print(list1)



#8. 
num = [23, 34, 'hello', 32, 56]
print("Number of items:", len(num))



#9.
num = [23, 34, 'hello', 32, 56]
num.reverse()
print(num)



#10.
list1 = [5, 10, 15, 20, 25, 50, 20]

index = list1.index(20)
list1[index] = 200

print(list1)
