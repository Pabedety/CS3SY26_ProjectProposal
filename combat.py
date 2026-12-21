#file for dice rolls and combat.
import random 



def diceroll(amount, type, modifier):
    #status: Complete
    #credit: Kerrwin Chua (Pabedety)
    #description: allows any amount of the SAME TYPE of dice to be rolled, exploding or not.
    total = 0
    #amount = amount of the dice to roll, input as int
    #type = d6? d20? etc. input as just 6 or 20
    #modifier = exploding or not. True = exploding
    for i in range(amount):
        print("rolled: ", end="")
        roll = random.randint(1, type)
        if(roll == type):
            if(modifier == True):
                total += (type-1)
                print(f"{type-1} E", end=" ")
                roll = random.randint(1, type)
                print(f"[{roll}]", end=" ")   
                total += roll
                break
            else:
                pass 
        total += roll 
        print(f"{roll}", end=" ")
    print()
    print(f"total: {total}")
            
    
    #rolled: 5, 5, [5], [5]
"""
for i in range(5):
    diceroll(2, 6, False)
"""