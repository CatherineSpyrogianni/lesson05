number = 10

efforts = 5
cnt = 0

entry = int(input("Guess the secret number: "))

while True:
    cnt += 1
    if cnt == efforts:
        print("Sorry,you didn't find the secret number! ")
        break

    if entry > number:
            print("Your guess is too high!")
    elif entry < number:
            print("Your guess is too low!")
    else:
        print("You found the secret number!")
        break
    entry = int(input("Guess the secret number: "))
