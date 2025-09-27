import math
mehfil_x,mehfil_y=0,0
cust_x,cust_y=6,7
range=7
distance=math.sqrt((cust_x-mehfil_x)**2+(cust_y-mehfil_y)**2)
if distance<=range:
    print("customer is with in  the range:")
else:
    print("customer is out of the range:")   