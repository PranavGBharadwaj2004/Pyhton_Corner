#Three students need to be selected from a group of four

from itertools import combinations
students=["Sinchana","Ankith","Chiranth","Vishwas"]
groups=combinations(students,3)

for group in groups:
    print(group)

#O/P:
#('Sinchana', 'Ankith', 'Chiranth')
#('Sinchana', 'Ankith', 'Vishwas')
#('Sinchana', 'Chiranth', 'Vishwas')
#('Ankith', 'Chiranth', 'Vishwas')