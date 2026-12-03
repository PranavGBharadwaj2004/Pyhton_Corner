na=["PGB", "AR", "M", "DF"]
m=[85, 89, 78, 98]
Stu=list(zip(na, m))
Stu=sorted(Stu, key=lambda student: student[1],reverse=True)
print(Stu)
