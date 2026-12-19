#1. Reverse a number without converting it into a string

num = 12345
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reverse:", rev)

#2. Check whether a number is palindrome

num = 121
temp = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#3. Armstrong number

num = 153
temp = num
total = 0
power = len(str(num))

while num > 0:
    digit = num % 10
    total += digit ** power
    num //= 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong")

#4. Factorial using loop

num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)

#5. Fibonacci series up to N terms

n = 10
a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

#6. Check whether a number is prime

num = 7

if num <= 1:
    print("Not Prime")
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

#7. Print prime numbers between 1 and 100

for num in range(2, 101):
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num, end=" ")

#8. Find GCD and LCM of two numbers

a = 12
b = 18

x = a
y = b

while y:
    x, y = y, x % y

gcd = x
lcm = abs(a * b) // gcd if gcd != 0 else 0

print("GCD:", gcd)
print("LCM:", lcm)

#9. Reverse a string without slicing

s = "python"
rev = ""

for ch in s:
    rev = ch + rev

print(rev)

#10. Check string palindrome

s = "madam"
rev = ""

for ch in s:
    rev = ch + rev

if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#11. Count vowels, consonants, digits and special characters

s = "Python123@"

vowels = 0
consonants = 0
digits = 0
special = 0

for ch in s:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Special:", special)

#12. Frequency of each character

s = "programming"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)

#13. First non-repeating character

s = "aabbcde"

for ch in s:
    if s.count(ch) == 1:
        print("First non-repeating:", ch)
        break

#14. Remove duplicate characters

s = "programming"
result = ""

for ch in s:
    if ch not in result:
        result += ch

print(result)

#15. Check whether two strings are anagrams

s1 = "listen"
s2 = "silent"

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")

#16. Find longest word in a sentence

sentence = "Python is a programming language"

words = sentence.split()
longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)


#17. Second-largest element without sort()

arr = [10, 20, 4, 45, 99]

first = second = float('-inf')

for num in arr:
    if num > first:
        second = first
        first = num
    elif first > num > second:
        second = num

if second == float('-inf'):
    print("No second-largest unique element")
else:
    print("Second largest:", second)

# 18. Remove duplicates without set()

arr = [1, 2, 2, 3, 4, 4, 5]
result = []

for num in arr:
    if num not in result:
        result.append(num)

print(result)

#19. Common elements between two lists

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = []

for num in a:
    if num in b and num not in common:
        common.append(num)

print(common)

#20. Move zeros to the end

arr = [0, 1, 0, 3, 12]

result = []

for num in arr:
    if num != 0:
        result.append(num)

zeros = len(arr) - len(result)
result.extend([0] * zeros)

print(result)

#21. Find missing number from 1 to N

arr = [1, 2, 4, 5]
n = 5

total = n * (n + 1) // 2
missing = total - sum(arr)

print("Missing number:", missing)

#22. Maximum difference where larger element appears later

arr = [2, 3, 10, 6, 4, 8]

min_value = arr[0]
max_diff = arr[1] - arr[0]

for i in range(1, len(arr)):
    max_diff = max(max_diff, arr[i] - min_value)
    min_value = min(min_value, arr[i])

print("Maximum difference:", max_diff)

#23. Rotate list right by K positions

arr = [1, 2, 3, 4, 5]
k = 2

k = k % len(arr)

result = arr[-k:] + arr[:-k]

print(result)

#24. Find all pairs whose sum equals target

arr = [2, 4, 3, 5, 7, 8]
target = 9

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            print(arr[i], arr[j])

#25. Frequency of each word in paragraph

text = "python is easy python is powerful"

words = text.split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)


#26. Merge two dictionaries and add common values

d1 = {'a': 10, 'b': 20}
d2 = {'b': 30, 'c': 40}

result = d1.copy()

for key, value in d2.items():
    result[key] = result.get(key, 0) + value

print(result)


#27. Sort dictionary based on values

d = {'a': 30, 'b': 10, 'c': 20}

result = dict(sorted(d.items(), key=lambda x: x[1]))

print(result)



#28. Student with highest marks

students = [
    {'name': 'Amit', 'marks': 80},
    {'name': 'Rahul', 'marks': 95},
    {'name': 'Priya', 'marks': 90}
]

highest = students[0]

for student in students:
    if student['marks'] > highest['marks']:
        highest = student

print(highest)


#29. Group words based on first character


words = ["apple", "ant", "ball", "bat", "cat"]

result = {}

for word in words:
    first = word[0]

    if first not in result:
        result[first] = []

    result[first].append(word)

print(result)


#30. Convert two lists into dictionary

keys = ['name', 'age', 'city']
values = ['Minaj', 22, 'Solapur']

result = dict(zip(keys, values))

print(result)


#31. Factorial using recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))


#32. Sum of digits using recursion

def sum_digits(n):
    if n == 0:
        return 0

    return n % 10 + sum_digits(n // 10)

print(sum_digits(1234))


#33. Implement own map() function

def my_map(func, items):
    result = []

    for item in items:
        result.append(func(item))

    return result

numbers = [1, 2, 3, 4]

print(my_map(lambda x: x * 2, numbers))


#34. Return only even numbers

def even_numbers(arr):
    result = []

    for num in arr:
        if num % 2 == 0:
            result.append(num)

    return result

print(even_numbers([1, 2, 3, 4, 5, 6]))


#35. Flatten a nested list

def flatten(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result

arr = [1, [2, 3], [4, [5, 6]]]

print(flatten(arr))

#36. Student Management System

students = {}

def add_student():
    sid = input("Enter ID: ")
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))

    students[sid] = {"name": name, "marks": marks}
    print("Student Added!")

def display():
    for sid, data in students.items():
        print(sid, data)

def search():
    sid = input("Enter ID: ")
    print(students.get(sid, "Student Not Found"))

def update():
    sid = input("Enter ID: ")

    if sid in students:
        students[sid]["name"] = input("New Name: ")
        students[sid]["marks"] = float(input("New Marks: "))
        print("Updated!")
    else:
        print("Student Not Found")

def delete():
    sid = input("Enter ID: ")
    if sid in students:
        del students[sid]
        print("Deleted!")
    else:
        print("Student Not Found")

while True:
    print("\n1.Add 2.Display 3.Search 4.Update 5.Delete 6.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        display()
    elif choice == '3':
        search()
    elif choice == '4':
        update()
    elif choice == '5':
        delete()
    elif choice == '6':
        break
    else:
        print("Invalid Choice")


#37. Bank Account Management

balance = 0
name = input("Enter account holder name: ")

while True:
    print("\n1.Deposit 2.Withdraw 3.Balance 4.Details 5.Exit")
    choice = input("Choose: ")

    if choice == '1':
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit Successful")

    elif choice == '2':
        amount = float(input("Withdraw amount: "))

        if amount > 0 and amount <= balance:
            balance -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance or Invalid Amount")

    elif choice == '3':
        print("Balance:", balance)

    elif choice == '4':
        print("Account Holder:", name)
        print("Balance:", balance)

    elif choice == '5':
        break



#38. Employee Salary Management

name = input("Employee Name: ")
basic = float(input("Basic Salary: "))

hra = basic * 0.20
da = basic * 0.10
gross = basic + hra + da

deduction = basic * 0.05
net = gross - deduction

print("Employee:", name)
print("Basic Salary:", basic)
print("HRA:", hra)
print("DA:", da)
print("Gross Salary:", gross)
print("Deduction:", deduction)
print("Net Salary:", net)


#39. Library Management System

books = {}

while True:
    print("\n1.Add Book 2.Display 3.Issue 4.Return 5.Search 6.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        book = input("Book Name: ")
        books[book] = True

    elif choice == '2':
        for book, available in books.items():
            print(book, "Available" if available else "Issued")

    elif choice == '3':
        book = input("Book Name: ")
        if books.get(book) is True:
            books[book] = False
            print("Book Issued")
        else:
            print("Book Not Available")

    elif choice == '4':
        book = input("Book Name: ")
        if book in books and books[book] is False:
            books[book] = True
            print("Book Returned")
        else:
            print("Invalid Return")

    elif choice == '5':
        book = input("Search Book: ")
        if book in books:
            print(book, "Available" if books[book] else "Issued")
        else:
            print("Book Not Found")

    elif choice == '6':
        break


#40. Task Management Application


tasks = {}

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Complete 6.Filter 7.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        task_id = input("Task ID: ")
        task = input("Task Name: ")
        tasks[task_id] = {"task": task, "completed": False}

    elif choice == '2':
        for tid, data in tasks.items():
            print(tid, data)

    elif choice == '3':
        tid = input("Task ID: ")
        if tid in tasks:
            tasks[tid]["task"] = input("New Task: ")
        else:
            print("Task Not Found")

    elif choice == '4':
        tid = input("Task ID: ")
        if tid in tasks:
            del tasks[tid]
        else:
            print("Task Not Found")

    elif choice == '5':
        tid = input("Task ID: ")
        if tid in tasks:
            tasks[tid]["completed"] = True
            print("Task Completed")
        else:
            print("Task Not Found")

    elif choice == '6':
        for tid, data in tasks.items():
            if data["completed"]:
                print(tid, data["task"], "Completed")
            else:
                print(tid, data["task"], "Pending")

    elif choice == '7':
        break


