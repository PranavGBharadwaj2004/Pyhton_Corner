#Generate diifferent arrangemets of three students

from itertools import permutations

stuidents=["A","B","C"]

for arrangement in permutations(stuidents):
    print(arrangement)

#O/P:
#('A', 'B', 'C')
#('A', 'C', 'B')
#('B', 'A', 'C')
#('B', 'C', 'A')
#('C', 'A', 'B')
#('C', 'B', 'A')

