import random

me = int(input("a number : "))

randomnumber = random.randint(1,100)

if me < randomnumber :
    print(randomnumber)
    print("its a good number ")
else:
    print(randomnumber)
    print("wrong Number")