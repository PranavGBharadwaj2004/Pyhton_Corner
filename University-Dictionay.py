na = ["PGB", "AR", "M", "DF"]
m = [85, 89, 78, 98]
Stu = dict(zip(na, m))
Stu = dict(sorted(Stu.items(), key=lambda student: student[1], reverse=True))
print(Stu)