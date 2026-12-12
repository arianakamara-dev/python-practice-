import random
secret = random.randint(1, 100)
guess = 0

while guess != secret:
    guess = int(input("Pick a number from 1 to 100: "))
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("You got it!")
