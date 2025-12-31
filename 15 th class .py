# def even_odd (num):
#     return num % 2==0

# numbers = [1,2,3,4,5]
# odd_even_numbers = map(even_odd, numbers)
# print(list(odd_even_numbers))

# def even_odd (num):
#     return num.upper()

# numbers = ["sudeep","suman","hello","hi","hell"]
# odd_even_numbers = map(even_odd, numbers)
# print(list(odd_even_numbers))

# def even_odd (num):
#      num = sum(num)
#      if num > 10:
#         return True
#      else:
#         return False


# numbers = [[1,2,4,3],[2,4,5],[5,3],[23,2]]
# odd_even_numbers = map(even_odd, numbers)
# print(list(odd_even_numbers))

#filter function
# def is_even(num):
#     return num %2!=0
# numbers = [1,2,3,4,5,6]
# even_numbers = filter(is_even, numbers)
# print(list(even_numbers))

#filter words who have len greater than 3
# def is_even(num):
#     if len(num) > 3:
#         return True
#     else:
#         return False

# numbers = ["sudeep","is","our"]
# even_numbers = filter(is_even, numbers)
# print(list(even_numbers))

#filter out the dictionary items based on some condition like 'name" key length greater than 5

# def is_even(item):
#     return len(item["name"]) > 5
        
    
# numbers = [{"name": "sudeep","age" : 20, "faculty": "python"},
#            {"name": "deep","age" : 20, "faculty": "python"}
#            ]
# even_numbers = filter(is_even, numbers)
# print(list(even_numbers))

#reduce function

# from functools import reduce
# def add(x,y):
#     return x+y
# numbers = [1,2,3,4,5]
# sumofnumbers = reduce(add, numbers)
# print(sumofnumbers)

#find the maximun number from the list using reduce function

# from functools import reduce
# def maxed(x,y):

#     if x>y:
#         return x
#     else:
#        return y
# numbers = [1,2,3,4,5]
# sumofnumbers = reduce(maxed, numbers)
# print(sumofnumbers)

