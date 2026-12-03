#Find the roduct of all numbers in a list

from functools import reduce

numbers=[2,3,4,5]
res=reduce(lambda x,y:x*y,numbers)

print("Product:",res)

#O/P:
#Product: 120