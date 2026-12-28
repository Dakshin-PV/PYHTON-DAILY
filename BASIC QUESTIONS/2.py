prev_num = 0
for i in range(0,10):
    sum = i + prev_num
    previous = prev_num
    print(f"The current value is {i}, the previous value is {previous} and Thier sum is {sum} ")
    prev_num = i