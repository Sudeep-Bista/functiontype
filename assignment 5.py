#Assignment 5
#Task 1: Recursive Palindrome (String Slicing)

def is_palindrome(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_palindrome(s[1:-1])
word = str(input("Enter word: "))
print(is_palindrome(word))


#Task 2: Sum of Digits (Mathematical Recursion)

def sum_of_digits(n):
    if n < 10:
        return n
    
    return (n % 10) + sum_of_digits(n // 10)

num = int(input("Enter a number: "))
print("Sum of digits:", sum_of_digits(num))

#Task 3: Display next leap year using recursion 

def is_leap(year):
    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

def next_leap_year(year):
    year += 1

    if is_leap(year):
        return year

    return next_leap_year(year)

y = int(input("Enter a year: "))
print("Next leap year is:", next_leap_year(y))
