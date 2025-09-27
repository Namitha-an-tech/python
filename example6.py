input_list = [[10, 20, 30], 50, [20, 10], [20]]
output_list = []
for i in input_list:
    if isinstance(i, list):  
        output_list.extend(i)
    else:                     
        output_list.append(i)
print(output_list)




list1_= [[10, 20, 30], 50, [20, 10], [20]]
for i in list1_:
    if type(i)==int:
        print(i)
    else:    
        for j in i:
            print(j)

