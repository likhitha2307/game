

print(''' *******************************************************************************/
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************''')
print("welcome to the treasure ..find it!")
def play_game():
 score=0
 choice_1=input("enter choice you choose 'left' or 'right'? ").lower()
 if choice_1 == "left":
    score+=1
    choice_2=input("now your are at cross road enter the choice that you wanted what do you choose 'swim' or 'wait' ?").lower()
    if choice_2=="wait":
       score+=1
       choice_3=input("now you are at a door there are three colours to choose 'red' 'blue' 'yellow' ").lower()
       if choice_3=="yellow":
         score+=1
         print("you win")
         print(f"congrats you reached the final level and you got a treasure and your score is {score}.")
       elif choice_3=="red":
         print(f"you lose and your score is {score}")
       elif choice_3=="blue":
         print(f"you lose and you score is {score}")
       else:
         print("you choose a wrong colour choose a colour from mentioned above")
    else:
     print(f"game over you lost with a score{score}")
 else:
  print(f"game over you lost with a score{score}")

while True:
    play_game()
    again = input("Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break
