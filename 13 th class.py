def leap(year):
    if (year % 400 ==0)or (year % 4 ==0 and year % 100 != 0):
        return year+4
   
    else:
        return leap(year+1)

print(leap(2021)) 
