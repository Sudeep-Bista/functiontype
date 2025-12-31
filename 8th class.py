#dictionary
#merging the dictionary 
#1. union merge
# d1 = {'a': 1, 'b': 2}
# d2 = {'b': 3, 'c': 4}

# d3 = d1 | d2
# print(d3)

# 2. update merge
# d1 = {'a': 1, 'b': 2}
# d2 = {'b': 3, 'c': 4}

# d1.update(d2)
# print(d1)

#keyword argument
# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }

# car.update({"color": "White"})

# print(car)
# print(id(car))
# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(id(car))

# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }

# car.pop("model")

# print(car)

# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# car.popitem()
# print(car)
# print(id(car))
# print(type(car))

#arithmatic operators
# x = 15
# y = 4
# #addition
# print(x + y)
# #substraction
# print(x - y)
# #multiplication
# print(x * y)
# #division
# print(x / y)
# #modulus
# print(x % y)
# #exponentiation
# print(x ** y)
# #floor division
# print(x // y)

#division
# x = 10
# y = 4
# print(x / y)

#comparison operators
# x = 5
# y = 3

# print(x == y)
# print(x != y)
# print(x > y)
# print(x < y)
# print(x >= y)
# print(x <= y)
# print(1<x<10)
# print(2<y<=3)
#empty list or set is equal to false
# listing = []
# seting = set()
# if listing and seting:
#     print(True)
# else:
#     print(False)

#task 2 
#not operators display opposite
# listing = [1,2,3,4]
# if not listing:
#     print(True)
# else:
#     print(False)

#assignment operators
# a= 10
# a+=20
# print(a)
# a-=20
# print(a)
# a*=20
# print(a)
# a/=20
# print(a)
# a%=20
# print(a)
# a//=20
# print(a)

#membership
# l = [1,2,3,4]
# b= [5,6,7,4]
# if 7 in b:
#     print(True)
# else:
#     print(False)
#membership in dictionary : to access the key car and to access the values car.values()

# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print("Ford" in car.values())
# if "brand" in car:
#     print(True)
# else:
#     print(False)

#to access the values in key
# result = car['year'] == 1964
# print(result)

#bitwise operators
