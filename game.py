# This is an escape room game!

# imports
import time
import math

# call variables
gameIsRunning = True;
room = "intro" # intro, room1, room2, room3, main
keys = 0

# room completment vars
room1Completed = False
room2Completed = False
room3Completed = False

# intro

print("Welcome to the escape room. There are three doors.")
print("Goal: Get keys from each door to unlock the main door.")
print("When you unlock the main door, you get out. You have an unlimited amount of time to do this.")
print("")
print("Good luck.")

time.sleep(5)

while gameIsRunning == True:
    if room == "intro":
        # clear screen effect
        print("")
        print("")
        print("")
        print("")
        print("")
        print("")

        print("Which room do you want to go in?")
        print("Room 1 - 1, Room 2 - 2, Room 3 - 3, Main Room - 4.")
        roomSelect = input("1-4:")

        if roomSelect == "1":
            room = "room1"
        elif roomSelect == "2":
            room = "room2"
        elif roomSelect == "3":
            room = "room3"
        elif roomSelect == "4":
            room = "main"
        else:
            print("Invalid Room Selector. Type in the number, not a letter.")

    elif room == "room1":
        if room1Completed == True:
            print("You completed this room already!")
            room = "intro"
        elif room1Completed == False:
            print("A secret puzzle awaits you. What is '3(x + 21) + 7(8 + x)'?")
        
            print("A: 10x + 99")
            print("B: 100x + 31")
            print("C: 1x + 1")
            print("D: 10x + 99!")
            print("E: 10x + 99!!")

            ansRoom1 = input("A-E: ")

            ansRoom1 = ansRoom1.lower()

            if ansRoom1 == "b" or ansRoom1 == "c" or ansRoom1 == "d" or ansRoom1 == "e":
                print("Answer incorrect.")
            elif ansRoom1 == "a":
                print("Correct!")
                print("You get one key!")
                time.sleep(3)
                keys = keys + 1
                room1Completed = True
                room = "intro"
            elif ansRoom1 == "virtualclassroomsarmsarm":
                print("dev mode enabled! :)")
                # debugging and time saving purposes
                room1Completed = True
                room2Completed = True
                room3Completed = True
                keys = 3
            else: 
                print("Invalid answer.")
        else:
            print("Variable invalid. Please reset your game.")
    elif room == "room2":
        if room2Completed == True:
            print("Great work! You can't redo this room to get more keys though.")
            room = "intro"
        elif room2Completed == False:
            print("A very basic question (for Python Programmers) awaits. How do you print a sentence in Python?")

            print("A: printSentence()")
            print("B: console.log();")
            print("C: print()")
            print("D: printToConsole()")
            print("E: 10!")

            room2Ans = input("A-E: ")
            room2Ans = room2Ans.lower()

            if room2Ans == "a" or room2Ans == "b" or room2Ans == "d" or room2Ans == "e":
                print("Answer is wrong. Try again!")
            elif room2Ans == "c":
                print("Correct! Great work.")
                print("One key to your name!")
                time.sleep(3)
                keys = keys + 1
                room2Completed = True
                room = "intro"
            else:
                print("Invalid answer choice.")
        else:
            print("Invalid variable. You may not continue. Please reset the game. Sorry.")
    elif room == "room3":
        if room3Completed == True:
            print("Great work! You can't redo this room to get more keys though.")
            room = "intro"
        elif room3Completed == False:
            print("A very complicated question (for everybody) awaits. What is the meaning of life?")

            print("A: 42")
            print("B: Nachos.")
            print("C: Coding")
            print("D: 42!")
            print("E: To be puppets in a big puppet show.")

            room3Ans = input("A-E: ")
            room3Ans = room3Ans.lower()

            if room3Ans == "b" or room3Ans == "c" or room3Ans == "d" or room3Ans == "e":
                print("Answer is wrong. Try again!")
            elif room3Ans == "a":
                print("Correct! Great work.")
                print("One key to your name!")
                time.sleep(3)
                keys = keys + 1
                room3Completed = True
                room = "intro"
            else:
                print("Invalid answer choice.")
        else:
            print("Invalid variable. You may not continue. Please reset the game. Sorry.")
    elif room == "main":
        if room1Completed == True and room2Completed == True and room3Completed == True and keys == 3:
            print("You did it. Great work.")
            print("You get... bragging rights!")
            room = "end"
        elif room1Completed == False or room2Completed == False or room3Completed == False or not(keys == 3):
            print('Not yet, my child. Complete everything, and collect ALL of the keys.')
        else:
            print("Something is off, my child. A variable has an unknown value. I am printing each value immediately.")
            print("room1Completed = " + str(room1Completed))
            print("room2Completed = " + str(room2Completed))
            print("room3Completed = " + str(room3Completed))
            print("keys = " + str(keys))

            print("Please reset your game. Thank you, my child.")
    elif room == "end":
        print("Great job! AMAZING WORK TO ALL.")
        print("(__ __)")
        print("(  __ -)")
        time.sleep(math.factorial(10))
        print(math.factorial(10))
    else:
        print("Something is off, my child. A variable has an unknown value. I am printing each value immediately.")
        print("room1Completed = " + str(room1Completed))
        print("room2Completed = " + str(room2Completed))
        print("room3Completed = " + str(room3Completed))
        print("keys = " + str(keys))
        print("room = " + room)

        print("Please reset your game. Thank you, my child.")






        
        


    
    
    





