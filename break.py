numbers = [1, 8, 7, 4, 11, 12, 2, 9, 2, 5]
search = 2
for number in numbers:
    print(number)
    if search == number:
        print("Found it!")
        break


if 2 in numbers:
    print("It exists!")
