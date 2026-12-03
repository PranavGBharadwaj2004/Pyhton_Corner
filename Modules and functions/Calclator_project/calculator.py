import math
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "Canot divide ny zero"
    return a/b
def power(a,b):
    return math.pow(a,b)

def square_root(a):
    if a<0:
        return "Invalid Input"
    return math.sqrt(a)