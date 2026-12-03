#cycle through three trafic light states

from itertools import cycle
lights=cycle(["RED","GREEN","YELLOW"])
for i in  range(8):
    print(next(lights))

#O/P:
#RED
#GREEN
#YELLOW
#RED
#GREEN
#YELLOW
#RED
#GREEN
