def match(num):
    if num[0]==num[-1]:
        return "The Values are matching. Hence, True"
    else:
        return "The Values are not matching. Hence, False"
value = match([10, 20, 30, 40, 10])
value1 = match([75, 65, 35, 75, 30])
print(value)
print(value1)