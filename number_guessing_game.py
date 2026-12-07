#number guessing game

import random
n=random.randint(1,50)
choice=0

while(g:= int(input("Guess: ")))!=n:
      if(g>50):
          print("Enter between choice 1 to 50")
      else:
          choice+=1
          print("higher" if n>g else "lower")

print(f"Correct!Total Choice taken: {choice+1}")

