def merge_value(list1,list2):
    list3 = []
    for num in list1:
        if num%2!=0:
            list3.append(num)
    for num in list2:
        if num%2==0:
            list3.append(num)
    print("The Values after merging:",list3)
list1 = [10, 20, 25, 30, 35]
list2 = [40, 45, 60, 75, 90]
merge_value(list1,list2)