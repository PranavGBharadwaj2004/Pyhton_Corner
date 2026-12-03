#Implement a queue from students waiting for a lab computer

from collections import deque

students=deque(["Siddarth","Ullas","Priya"])
students.append("PGB")
print("Queue",students)

student=students.popleft()
students.appendleft("Samrudh")

print("Processing:",student)
student=students.pop()
print("Remainig:",students)

#O/P
#Queue deque(['Siddarth', 'Ullas', 'Priya', 'PGB'])
#Processing: Siddarth
#Remainig: deque(['Samrudh', 'Ullas', 'Priya'])

#first PGB gets poped

#Function modules