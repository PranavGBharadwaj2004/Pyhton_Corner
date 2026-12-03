#Genet=rate all possible comnbnations of sizes and colors

from itertools import product

sizes=["S","M","L"]
colors=["Red","Blue"]

for item in product(sizes,colors):
    print(item)

'''('S', 'Red')
('S', 'Blue')
('M', 'Red')
('M', 'Blue')
('L', 'Red')
('L', 'Blue')'''