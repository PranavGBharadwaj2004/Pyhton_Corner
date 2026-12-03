# Lambda Functions
# A lambda funtion is a small anonymous function
# Used wth built in function like map(),filter() and sort()
# map() applies a function to every item in an iteratble
# reduce() applies a function cumulatively to the elements of an iteratable
# A lambda function can take any number

#An online store wanrts to calculate the discounted price of a product

price=float(input("enter Product price:"))
discount=float(input("Enter discounted percentage:"))

final_price=lambda p,d:p-(p*d/100)

print("Final price: $",final_price(price,discount))

