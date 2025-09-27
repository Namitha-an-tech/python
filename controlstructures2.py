user_loc=(10,15)
d1_loc=(12,18)
d2_loc=(2,5)
def dist(point_1,point_2):
    total_dist=((point_2[0]-point_1[0])**2)+((point_2[1]-point_1[1])**2)**0.5
    return total_dist
def driverAssign(user,d1,d2):

    if dist(user,d1)<dist(user,d2):
        print("cab allocated to D1")
    else:
        print("cab allocated to D2")
driverAssign(user_loc,d1_loc,d2_loc)  


import math
print(math.dist(user_loc,d1_loc))
print(".........................")
print(math.dist(user_loc,d2_loc))

    