#Combine multiple lists into a single sequence

from itertools import chain

cse=["Suresh","Mahesh"]
ece=["Harish","Reena"]
ise=["Meena","Teena"]

students=chain(cse,ece,ise)

for student in students:
    print(student)

#O/P:
#Suresh
#Mahesh
#Harish
#Reena
#Meena
#Teena