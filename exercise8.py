N = int(input("Give a number: "))

while N>= 20 or N<=3:
    N = int(input("Give a number between 3 and 20: "))
list = []
for cnt in range(0,N):
    list.append(int(input("Give the " + str(cnt+1)+ "th" + " number: ")))

list.sort()

print(list)




