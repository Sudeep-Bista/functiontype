# def fibonacci(n):
#   if n <= 1:
#     return n
#   else:
#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(10))
#sum of natural number using recursive function
# def sum_natural(n):
#     if n == 0:
#         return 0
    
#     else:
#         return n + sum_natural(n - 1)
# print(sum_natural(5))

def find_smallest(lst):
    if len(lst) == 1:
        return lst[0]
    

    return min(lst[0], find_smallest(lst[1:]))

numbers = [7, 12, 9, 11, 5]
print("Smallest number:", find_smallest(numbers))


  
