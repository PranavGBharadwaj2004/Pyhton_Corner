marks=list(map(int,input("Enter student marks:").split()))
eligible=list(filter(lambda marks: marks>=80,marks))
print("All Marks:",marks)
print("Scholership Eligible:",eligible)