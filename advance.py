#1. Find data type of every value in a mixed list

my_list = [10, 10.5, "Hello", True, 5+2j]

for i in my_list:
    print(i, type(i))

    #2. Convert nested list into tuple of tuples

    my_list = [[1, 2], [3, 4], [5, 6]]

result = tuple(tuple(i) for i in my_list)

print(result)

#3. Remove duplicates while preserving order

my_list = [10, 20, "Hello", 10, 30, "Hello"]

result = []

for i in my_list:
    if i not in result:
        result.append(i)

print(result)

#4. Check whether a number is power of 2

n = int(input("Enter number: "))

if n > 0 and (n & (n - 1)) == 0:
    print("Power of 2")
else:
    print("Not power of 2")

  #5. Swap two numbers using XOR

    a = 10
b = 20

a = a ^ b
b = a ^ b
a = a ^ b

print("a =", a)
print("b =", b)

#6. Divisible by both 4 and 6

n = int(input("Enter number: "))

if n % 4 == 0 and n % 6 == 0:
    print("Divisible")
else:
    print("Not divisible")

#7. Electricity bill calculation

units = int(input("Enter units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10

print("Total Bill:", bill)

#8. Check whether three sides form a triangle

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a + b > c and a + c > b and b + c > a:
    print("Valid Triangle")
else:
    print("Invalid Triangle")

#9. Find type of triangle

a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Invalid Triangle")

#10. Simple ATM menu

balance = 5000

print("1. Withdraw")
print("2. Deposit")
print("3. Balance")

choice = int(input("Enter choice: "))

if choice == 1:
    amount = int(input("Enter amount: "))
    if amount > 0 and amount <= balance:
        balance -= amount
        print("Withdraw successful")
    else:
        print("Invalid amount")
elif choice == 2:
    amount = int(input("Enter amount: "))
    if amount > 0:
        balance += amount
        print("Deposit successful")
    else:
        print("Invalid amount")
elif choice == 3:
    print("Balance:", balance)
else:
    print("Invalid choice")

#11. Income tax using tax slabs (example rates)

income = float(input("Enter annual income: "))

if income <= 300000:
    tax = 0
elif income <= 600000:
    tax = (income - 300000) * 0.05
elif income <= 900000:
    tax = 15000 + (income - 600000) * 0.10
else:
    tax = 45000 + (income - 900000) * 0.15

print("Tax:", tax)

#12. Menu-driven calculator

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice: "))

if choice == 1:
    print(a + b)
elif choice == 2:
    print(a - b)
elif choice == 3:
    print(a * b)
elif choice == 4:
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid choice")

#13. Print prime numbers between 1 and n

n = int(input("Enter n: "))

for num in range(2, n + 1):
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num)

#14. Factorial using loop

n = int(input("Enter number: "))
fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial:", fact)

#15. Fibonacci series

n = int(input("Enter terms: "))

a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

#16. Armstrong number

n = int(input("Enter number: "))
temp = n
total = 0
power = len(str(n))

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong")

#17. Reverse number and check palindrome

n = int(input("Enter number: "))
temp = n
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

print("Reverse:", rev)

if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#18. GCD of two numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b:
    a, b = b, a % b

print("GCD:", abs(a))

#19. String palindrome function

def palindrome(s):
    if s == s[::-1]:
        return True
    return False

s = input("Enter string: ")

print(palindrome(s))

#20. Count vowels and consonants

def count(s):
    vowels = 0
    consonants = 0

    for ch in s.lower():
        if ch in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)

count(input("Enter string: "))

#21. Simple and compound interest

def interest(p, r, t):
    si = (p * r * t) / 100
    ci = p * (1 + r / 100) ** t - p

    print("Simple Interest:", si)
    print("Compound Interest:", ci)

interest(1000, 5, 2)

#22. Return all factors

def factors(n):
    result = []

    for i in range(1, n + 1):
        if n % i == 0:
            result.append(i)

    return result

print(factors(12))

#23. Second-largest number in list

def second_largest(lst):
    unique = sorted(set(lst))

    if len(unique) < 2:
        return "No second largest"

    return unique[-2]

print(second_largest([10, 20, 40, 30, 40]))

#24. Merge two lists without duplicates

a = [1, 2, 3]
b = [3, 4, 5]

result = []

for i in a + b:
    if i not in result:
        result.append(i)

print(result)

#25. Second-largest and second-smallest

lst = [10, 20, 30, 40, 50]

unique = sorted(set(lst))

if len(unique) >= 2:
    print("Second Smallest:", unique[1])
    print("Second Largest:", unique[-2])
else:
    print("Not enough elements")

#26. Rotate list left by k positions

lst = [1, 2, 3, 4, 5]
k = 2

k = k % len(lst)
result = lst[k:] + lst[:k]

print(result)

#27. Separate even and odd numbers

lst = [1, 2, 3, 4, 5, 6]

even = []
odd = []

for i in lst:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even:", even)
print("Odd:", odd)

#28. Common elements between two lists

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = []

for i in a:
    if i in b and i not in common:
        common.append(i)

print(common)

#29. Frequency of each element in tuple

t = (1, 2, 2, 3, 3, 3)

for i in set(t):
    print(i, ":", t.count(i))

#30. Union, intersection and difference

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)

#31. Check subset

a = {1, 2}
b = {1, 2, 3, 4}

if a.issubset(b):
    print("Subset")
else:
    print("Not Subset")

#32. Word frequency in sentence

sentence = input("Enter sentence: ")

words = sentence.lower().split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)

#33. Create dictionary from two lists

keys = ["name", "age", "city"]
values = ["Ali", 22, "Solapur"]

result = dict(zip(keys, values))

print(result)

#34. Sort dictionary by values

d = {"A": 30, "B": 10, "C": 20}

result = dict(sorted(d.items(), key=lambda x: x[1]))

print(result)

#35. Count lines, words and characters

with open("data.txt", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()
characters = len(data)

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", characters)

#36. Copy even-numbered lines

with open("input.txt", "r") as f:
    lines = f.readlines()

with open("output.txt", "w") as f:
    for i in range(1, len(lines), 2):
        f.write(lines[i])

print("Even lines copied")

#37. Handle invalid integer inputtry:
  
  try:
    n = int(input("Enter integer: "))
    print("Number:", n)

except ValueError:
    print("Invalid input! Enter integer only.")

#38. Handle file not found

try:
    f = open("data.txt", "r")
    print(f.read())
    f.close()

except FileNotFoundError:
    print("File not found")

#39. Random password generator

import random
import string

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(8):
    password += random.choice(characters)

print("Password:", password)

#40. Calculate days between two dates

from datetime import date

d1 = date(2026, 1, 1)
d2 = date(2026, 12, 13)

difference = abs((d2 - d1).days)

print("Days:", difference)



