#set
#Q1
fruits = {'aaple','mango','orange','kiwi'}
print(fruits)

#Q2
colors = {'red','blue','pink','green'}
print(len(colors))

#Q3
s = {10,20,30}
s.add(40)
print(s)

#Q4
language = {"python","java"}
language.update(["c++","javascript"])
print(language)

#Q5
s = {10,20,30,40}
s.remove(30)
print(s)


#Q6
fruits = {'apple','mango','orange'}
if "mango" in fruits :
    print("Exists")
else :
    print("not exists")

#Q7
s = {1, 2, 3, 4, 5}
s.clear()
print(s)

#Q8
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.union(B))

#Q9
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print(A.intersection(B))

#Q10
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}

print(A - B)

#Q11
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.symmetric_difference(B))

#Q12
lst = [10, 20, 30, 10, 20, 40, 50]

unique = list(set(lst))
print(unique)

#Q13
python_students = {"Amit", "Ravi", "Sita"}
java_students = {"Ravi", "Sita", "John"}

print(python_students & java_students)

#Q14
A = {1, 2}
B = {1, 2, 3, 4, 5}

print(A.issubset(B))

#Q15
visitors = ["Tom", "Sam", "Tom", "John", "Sam"]

print(set(visitors))

#Q16
visitors = ["Tom", "Sam", "Tom", "John", "Sam"]

print(set(visitors))

#Q17
emp1 = {"Python", "SQL", "Excel"}
emp2 = {"Python", "Java", "SQL"}

print(emp1 & emp2)

#Q18
store1 = {"Rice", "Sugar", "Oil"}
store2 = {"Sugar", "Tea", "Coffee"}

print(store1 ^ store2)

#Q19
day1 = {"A", "B", "C", "D"}
day2 = {"B", "C", "E"}

print("Present both days:", day1 & day2)

#Q20
sentence = "python is easy and python is powerful"

words = set(sentence.split())

print(words)

#Challenges

#Q1
numbers = [10, 20, 30, 40, 40, 50]

unique = sorted(set(numbers))

print("Second Largest:", unique[-2])

#Q2
sentence = input("Enter a sentence: ")

vowels = set("aeiou")

found = vowels.intersection(sentence.lower())

print("Count:", len(found))
print("Vowels:", found)

#Q3
s1 = "python is easy"
s2 = "python is powerful"

common = set(s1.split()) & set(s2.split())

print(common)

#Q4
s1 = input("Enter first word: ")
s2 = input("Enter second word: ")

if set(s1.lower()) == set(s2.lower()):
    print("Possible Anagram")
else:
    print("Not Anagram")

#Q5    
text = input("Enter a string: ")

print(set(text))

