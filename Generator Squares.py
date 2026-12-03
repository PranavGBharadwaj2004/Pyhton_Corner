#Generator+lazy method
def numbers():
    print("Starting generator")
    for i in range(1,4):
        print("Producing",i)
        yield i

print("Creating generator\n")
g=numbers()

print("Generator created\n")
print("requesting first value\n")
print(next(g))

print("\nRequesting secong value\n")
print(next(g))


#O/P
#Creating generator

#Generator created

#requesting first value

#Starting generator
#Producing 1
#1

#Requesting secong value

#Producing 2
#2

