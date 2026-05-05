print("welcome to adventure game!")
print("you are in a forest")
direction=input ("do you go left or right")
if direction=="left":
    action=input("you see a box.open it(yes/no)")
    if action=="yes":
        print ("you found gold!")
    if action=="no":
        print ("you missed the treasure")
    if direction=="right":
        print ("A lion is chasing you")
    
