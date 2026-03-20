list = [1, 2, 3, 4, 20, 6, 7, 8, 9, 10]
cnt = 1
maximum = list[0]
while cnt < len(list):
    if list[cnt] > maximum:
        maximum = list[cnt]
    cnt += 1
print(maximum)