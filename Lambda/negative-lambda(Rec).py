#Positive and negative using lambda
x=int(input("Enter a number"))
check=lambda x:"Positive" if x>0 else"Negative"
print(check(x))