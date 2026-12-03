#Group students according to their department

from collections import defaultdict

students=[("Anita","CSE"),("Rahul","ECE"),("Priya","CSE"),("Arjun","ISE")]
departments=defaultdict(list)

for name,department in students:
    departments[department].append(name)

for department,names in departments.items():
    print(department,":",names)

#O/P
#CSE : ['Anita', 'Priya']
#ECE : ['Rahul']
#ISE : ['Arjun']