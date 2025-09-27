input=['A','B','C','D','E','F','G','H']
l1=[]
l2=[]
x=0
while x<8:
    if x%2==0:
        l1.append(input[x])
    else:
        l2.append(input[x])
    x=x+1
print(l1,l2)        


