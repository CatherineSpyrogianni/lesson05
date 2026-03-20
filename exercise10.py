frients = ["Terpsi", "Nick", "Jim"]
guests = ["Pam", "Nick", "Jim", "Terpsi", "Anna", "Cloe", "Kim", "Joan", "Vaso", "Katy"]

cnt = 0

for frient in frients:
    if frient in guests:
        cnt +=1
print("There are " + str(cnt) + " frients invited in the party!")

if cnt < 2:
    print("I can't come to the party")
else:
    print("I will come!")