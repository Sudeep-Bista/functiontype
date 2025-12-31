# Task 1: The "FizzBuzz" Classic (Pattern Logic)
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


#Task 2: Find the Maximum and Minimum (Array Traversal)
numbers = [23, 45, 12, 56, 89, 3, 44]

n1 = numbers[0]
n2 = numbers[0]

for i in numbers:
    if i > n1:
        n1 = i

    if i < n2:
        n2 = i
   
print("The Maximum number is :", n1)
print("The Minimum number is :", n2)

#Task 3: Reverse a Number (Mathematical Loop)
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)

#Task 4: Prime Number Checker (Efficiency Logic)

num = int(input("Enter a number: "))

if num <= 1:
    print("Not Prime")
else:
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime Number")
    else:
        print("Not Prime")

#Task 5: The Fibonacci Sequence (Algorithmic Thinking)

N = int(input("Enter the number of Fibonacci terms: "))

previous = 0
current = 1

print("Fibonacci sequence:")

for i in range(N):
    print(previous, end=" ")
    previous, current = current, previous + current

