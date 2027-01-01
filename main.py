import random as r
c = r.choice(range(99,101))
u = -1
co = 0
print("Game Start".center(60, "*"))
print("Let see can you win the game in 3 Attempts".center(60, "*"))
while u!=c:
        co += 1
        u = int(input("Guess the Number: "))
        if u>c:
            print(f"Kindly enter lower No.")
        elif u<c:
            print(f"Kindly enter higher No.")

if co==1:
    print("Title : ONE ABOVE All".center(45, "*"))
    print(f"Congratulation you Guess the number {c} with in 1 Attempts")      
elif 2<=co<= 3:
    print("Title : HEROBRINE".center(45, "*"))
    print(f"Congratulation you Guess the number {c} with in 3 Attempts")
elif 4<=co<=5:
    print("Title : MASTER".center(45, "*"))
    print(f"Congratulation you Guess the number {c} with in 5 Attempts")
else:
    print(f"Congratulation, You have Guesed the number {c} in {co} Attempt")
        




