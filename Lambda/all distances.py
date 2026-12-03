import math

x1, y1 = 2, 3
x2, y2 = 7, 9

# 1.Euclidean Distance
euclidean = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# 2.Manhattan Distance
manhattan = abs(x2 - x1) + abs(y2 - y1)

# 3.Minkowski Distance (p = 3)
p = 3
minkowski = (abs(x2 - x1)**p + abs(y2 - y1)**p)**(1/p)

# 4.Chessboard Distance
chessboard = max(abs(x2 - x1), abs(y2 - y1))

print("Euclidean Distance:", euclidean)
print("Manhattan Distance:", manhattan)
print("Minkowski Distance:", minkowski)
print("Chessboard Distance:", chessboard)
