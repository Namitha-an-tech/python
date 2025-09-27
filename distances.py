import math
def euclidean_distance(x1,x2,y1,y2):
    return math.sqrt((x2-x1)**2+(y2-y1)**2)
print("Euclidean distance is:",euclidean_distance(1,2,3,4))