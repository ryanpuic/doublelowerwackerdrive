#Ryan Payawal
#rapaya

# I am aware that AI tools were allowed/ even encouraged for this project. However,
# I chose not to utilize AI whatsoever. The AI statement at the bottom remains true.




from GameMap import gameMap
import random

# ---------- Global Variables ----------
# random.seed(1121) # seed the random number generator to generate the same sequence for testing
player_location = random.randint(1,20) #random location
trips = 8
gameState = True
landmarksFound = 0
win = False
landmarksRevealed = 0

# i wanted to make each landmark in a separate part of the map, not on 
landmark1 = random.randint(1,7)
while landmark1 == player_location:
    landmark1 = random.randint(1,7) 

landmark2 = random.randint(8,15)
while landmark2 == player_location:
    landmark2 = random.randint(8,15)
    

landmark3 = random.randint(16,20)
while landmark3 == player_location:
    landmark3 = random.randint(16,20)

landmarksToReveal = [landmark1, landmark2, landmark3]

#the following code shows where the landmarks are for testing purposes,
#but should be commented out for actual gameplay

'''
gameMap.set_highlight(landmark1,"cyan")
gameMap.set_highlight(landmark2,"cyan")
gameMap.set_highlight(landmark3,"cyan")
'''




def main():
    global gameState
    global trips
    global player_location
    global landmarksRevealed
    global landmark1
    global landmark2
    global landmark3
    
    """
    The main game loop.
    Give the player a simple menu to either move or quit.
    """
  

    # print welcome
    print("You're visiting Chicago, near the SEARS tower.")
    print()
    print("The sounds of CONSTRUCTION begin to quiet..")
    print()
    print("You've taken a wrong turn, and find yourself in...")
    print()
    print()
    print("...SUB LOWER WACKER DRIVE")
    print()
    print()
    print("You must find all three landmarks to triangulate your location to escape!")
    print()
    



    # print menu options 

    menuChoice = getMenu()
    if menuChoice == 1:
        gameState = False

    

    #The main loop starts here - the above code is added in the case
    #that the player quits right away

    while gameState == True:
        gameMap.set_highlight(player_location,"red")
        if menuChoice == 3:
            gameMap.print_map()
            menuChoice = getMenu()
        elif menuChoice == 1:
            gameState = False
        elif menuChoice == 2:

            print(f"You can move to: {gameMap.get_neighbors(player_location)}")
            moveChoice = int(input("Where to?"))
            while(moveChoice not in gameMap.get_neighbors(player_location)):
                print("You can't go there.")
                print(f"You can move to: {gameMap.get_neighbors(player_location)}")
                moveChoice = int(input("Where to?"))
            player_location = moveChoice
            trips -= 1
            
            sideQuestCheck()
            landmarkCheck()

            winCheck()
            updateGameState()


            if gameState == True:
                menuChoice = getMenu()

    if(win == True):
        print("You found all three landmarks! You win!")
    elif(menuChoice == 1):
        print("Giving up?")
    else:
        print("Looks like you've run out of gas. Game Over!")
    
    print()
    print("Goodbye!")
    

def getMenu():
    global landmarksFound
    if(gameState == True):
        print()
        print(f"You are at location {player_location}.")
        print(f"You have {trips} trips remaining...")
        print(f"{landmarksFound} landmarks found.")
        userInput = int(input("[1] to quit - [2] to move - [3] to show map"))
        while (userInput != 1 and userInput != 2 and userInput != 3):
            print("Yikes. Read carefully.")
            userInput = int(input("[1] to quit - [2] to move - [3] to show map"))
        return userInput 

#sideQuestCheck essentially goes through possible variations of 
#events/minigames the player can encounter, triggered whenever
#they move.
def sideQuestCheck():
    global landmarksToReveal
    global trips
    global landmarksRevealed
    global landmark1
    global landmark2
    global landmark3
    global landmarksFound
    if random.randint(1,3) == 3:
        print()
        print("What a stroke of luck!")
        print()
        print("(You find a tank of gas. +5 trips)")
        trips += 5

    
    elif random.randint(1,2) == 2:
        print()
        print("Unfortunately, this road is littered with potholes.")
        print()
        print("You spend extra gas driving carefully. -2 trips")
        if trips > 0:
            trips -= 2
        else:
            trips = 0


    # another if statement on purpose, these are the extra credit NPC's

    # NPC 1 - Trivia man

    if random.randint(1,7) == 4:
        print()
        print("A man approaches you, asking:")
        print()
        if (random.randint(1,2) == 1):
            guess = input("What is the tallest building in Chicago called? (ANSWER IN CAPS)")
            if guess != ("SEARS"):
                if trips > 0:
                    trips -= 5
                    print('Incorrect. -5 trips')
                else:
                    print("Incorrect. And you're out of gas!")
            else:
                print("Correct! You must be from Chicago.+5 trips")
                trips += 5
        else:
            guess = input("There are two seasons in Chicago. Winter and _____. (ANSWER IN CAPS)")
            if guess != ("CONSTRUCTION"):
                if trips > 0:
                    trips -= 5
                    print('Incorrect. -5 trips')
                else:
                    print("Incorrect. And you're out of gas!")
            else:
                print("Correct! You must be from Chicago. +5 trips")
                trips += 5

    #NPC 2 - Gambler woman

    elif random.randint(1,6) == 4:
        print()
        print("A woman approaches you, asking:")
        print()
        choice = input("Bet 5 trips to reveal a landmark? [Y/N]")
        while(choice != "Y" and choice != "N"):
            choice = input("Not valid input, bet 5 trips to reveal a landmark? [Y/N]")
        if (trips >= 5 and landmarksRevealed < 3):
            if(choice == "N"):
                print("Suit yourself!")
                print()
            else:
                if(random.randint(1,2) == 1):
                    print()
                    print("...the coin flips in your favor!")
                    print()
                    print(f"Keep your trips, go to {landmarksToReveal[0]}!")
                    gameMap.set_highlight(landmarksToReveal[0], "cyan")
                    print()
                    print("I hope this good luck continues for you.")
                    print()
                    landmarksToReveal.remove(landmarksToReveal[0])
                    landmarksFound += 1
                else:

                    print()
                    print("...Unfortunately...")
                    print()
                    print("...looks like luck evades you. -5 trips")
                    print()
        else:
            print("You either don't have enough trips to bet,")
            print("or you already know where all the landmarks are.")
            print()
            print("...hopefully not the first?")
            print()


def winCheck():
    global landmarksFound
    global win
    global gameState
    if landmarksFound == 3:
        win = True
        gameState = False

def updateGameState():
    global trips
    global gameState
    if trips <= 0:
        gameState = False

def landmarkCheck():
    global player_location
    global landmark1
    global landmark2
    global landmark3
    global landmarksFound

    if player_location == landmark1:
        landmarksFound += 1
        print()
        print(f"You found a landmark! Only {3 - landmarksFound} left to find...")
        landmark1 = -1
    elif player_location == landmark2:
        landmarksFound += 1
        print()
        print(f"You found a landmark! Only {3 - landmarksFound} left to find...")
        landmark2 = -1
    if player_location == landmark3:
        landmarksFound += 1
        print()
        print(f"You found a landmark! Only {3 - landmarksFound} left to find...")
        landmark3 = -1
    


# ---------- Run the Program ----------
if __name__ == "__main__":
    main()
