import random
quesions=[
    "What is a Python moduule?",
    "What is apython pacakge?",
    "What is recursion?",
    "What is a lambda function?",
    "What is a dictionary?",
    "What is inheritence?",
    "What is ploymorphism?",
    "What is exception handling?",
    "What is file handling?",
    "What is a Constructor?"
]

quesion=random.choice(quesions)

print("---------Python Quiz--------")
print("Quesions")
print(quesion)

answer=input("\nEnter your answer:")

print("\nYour answer:",answer)
print("Answer recorded successfully!!")