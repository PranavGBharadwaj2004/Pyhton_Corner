# A university has a student records containing names and marks. The records need to be arranged in the sorted order
Stu=[("PGB",85),("AR",89),("M",78),("DF",98)]
Stu=sorted(Stu,key=lambda student:student[1],reverse=True)
print(Stu)