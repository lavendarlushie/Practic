# ------------------- Operators 1 -------------------
result = (2 + 3) * (4 - 1)
print(result)

# ------------------- Operators 2 -------------------
a, b, c = 5, 10, 5
check = (a == c) and (b > a)
print(check)

# ------------------- Datatypes 1 -------------------
my_list = [10, "Hello", True]
for item in my_list:
    print(item, type(item))

# ------------------- Datatypes 2 -------------------
s = "123.45"
f = float(s)
print(f)

# ------------------- Conditional Statements 1 -------------------
score = 75
if score >= 90:
    print("Distinction")
elif score >= 60:
    print("Pass")
else:
    print("Fail")

# ------------------- Conditional Statements 2 -------------------
year = 2024
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

# ------------------- Date Time Module 1 -------------------
from datetime import date, timedelta, datetime
today = date.today()
one_week_ago = today - timedelta(weeks=1)
print(today - one_week_ago)

# ------------------- Date Time Module 2 -------------------
now = datetime.now()
if now.hour < 12:
    print("AM")
else:
    print("PM")

# ------------------- Loops 1 -------------------
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# ------------------- Loops 2 -------------------
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)

# ------------------- Functions 1 -------------------
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
print(is_prime(7))

# ------------------- Functions 2 -------------------
def sum_list(numbers):
    return sum(numbers)
print(sum_list([1, 2, 3, 4, 5]))

# ------------------- Turtle 1 -------------------
import turtle
t = turtle.Turtle()
colors = ["red", "green", "blue"]
for i in range(3):
    t.color(colors[i])
    t.forward(100)
    t.left(120)

