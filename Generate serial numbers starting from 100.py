from itertools import count
serial=count(100)

for i in range(5):
    print(next(serial))

#O/P:
#100
#101
#102
#103
#104     