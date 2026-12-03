# A university provides a scholerahip to students who score at least 80 marks
marks=int(input("Enter marks: "))
s=lambda x:"Eligible for scholarship"if x >= 80 else"Not eligible"
print(s(marks))