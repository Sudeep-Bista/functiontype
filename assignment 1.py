#list of color
l = ["red","green","blue"]
#access second element of the list
print(l[1])
#update first element to yellow
l[0] ="yellow"
print(l)
#slice to get the last two element
print(l[1:3])
#length of the list
print(len(l))



#Flatten the tuple
data = ((2,3),(4,3),(1,5))
flattened = tuple(x for pair in data for x in pair)
print(flattened)


#remove duplicates
numbers = (1, 2, 2, 3, 3, 4, 4, 4, 5)
new_numbers = tuple(set(numbers))
print(new_numbers)
