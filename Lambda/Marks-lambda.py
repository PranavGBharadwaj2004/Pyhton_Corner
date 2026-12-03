#A student has marks stored as list
# The system needs to increase every marks by 5 bonus marks,subject to a maximum of 100

m=list(map(int,input("Enter marks seperated by spaces: ").split()))
u_m=list(map(lambda x: min(x+5,100),m))

print("Original marks:",m)
print("Updated marks:",u_m)