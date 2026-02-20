
#Jamil Bakar
#CPSC 230
#assignment 2

import random

COIN = random.randint(1,2)
RPS = random.randint(1,3)
Die = random.randint(1,12)
PlayerDice = random.randint(1,12)
goldBars = 0
riddle =(1,2,3)
rounds =(1,2,3)
words =['paraphernalia','minotaur','luck','pendulum']

print('\n!!!Welcome to Vermillion Castle, where both death and riches await you.!!!')

print('\nChoose carefully though, because not everything may be what it seems.\n')

print("In every room there will be a game and if you win the game, \n"
       "you gain a treasure, if you lose, well you'll find out when it happens.\n"
       " \nBut you're also human, and you'll be asked to choose a random number to save your life."
       'Without further delay, Let the adventure start')

door=int(input('\npick a door: 1 or 2 -- '))

if door == 1:
    print('\nWELCOME TO DOOR 1.\n'
          'In front of you is a coin flipping machine,\n'
          'place a coin from the bin next to it and choose either heads or tails')

    heads_tails = input('           heads or tails: ')
    #checks the correctness of the input
    while heads_tails != 'heads' and heads_tails != 'tails': 
       print('wrong choice')

       heads_tails = input('           heads or tails: ')

       if heads_tails == 'heads' or heads_tails == 'tails':
           break
    #refers back to the random number and returns heads if the random number is one
    if COIN == 1:
        coin = 'heads'
     #refers back to the random number and returns tails if the random number is one  
    elif COIN == 2:
        coin = 'tails'
    #compares the input and the system code and if they are the same player wins
    if heads_tails == coin:
         print('Hooray, you got it right.\n'
              'You have won a 20 ounce gold bar.\n'
              'You can take it and win the game or continue for a better prize')
         goldBars+= 1
         #player can choose to continue or leave 
         next = input('continue or exit: ')
         
         if next == 'exit':

            print('\n              You have won a gold bar.\n'
                  '               THANK YOU FOR PLAYING\n')
            quit()
         if next == 'continue':
            print('\nwelcome to door 3\n'
                   '\nYou have 10 guesses to get the right word\n')
            #gets a random word from the list 'words'
            word = random.choice(words)

            num_guesses = 10
            #returns '*' for the length of the word given
            hidden_word = '*' * len(word)
            
            guess = 1
            # A while loop that runs when guess is less than the num_guesses and hidden word
            while guess <= num_guesses and '*' in hidden_word: 
                print(hidden_word)
                user_input = input(f'Enter a character (guess no.{guess}): ')
                if len(user_input) == 1:
                    num_occurrences = word.count(user_input)
                    position = -1
                    for occurrence in range(num_occurrences):
                        position = word.find(user_input, position+1)  
                        hidden_word = hidden_word[:position] + user_input + hidden_word[position+1:]
                    guess += 1
            if not '*' in hidden_word:
                print('\nWinner!\n'
                      '\nYou won a 20 ounce gold bar.\n'
                      '\nWould you wish to continue? yes/no')
                goldBars+= 1
                nextdoor = input()
                if nextdoor == 'yes':
                    #random death... if the system chooses the number the player dies
                    rand = random.randint(0,1)
                    if rand == 0:
                        print('You are lucky. You survive and gain another gold bar')
                        goldBars += 1
                    else:
                        print("A small needle shoots out of the wall. It's poisonus and stings you on the neck\n"
                              "\n               !!!!!YOU DIE!!!!!\n")
                        #quits the entire code(game) if the player dies.
                        quit()
                    print('You leave the room and enter a creepy hallway.\n'
                          'Theres cobwebs everywhere and as you struggle to get the web out of your hair\n'
                           'you stumble and fall onto 2 doors labelled 4 and 5.')
                    door4and5 = int(input("\n              !!!Choose a door!!!!!!\n(4/5): \n"))
                    if door4and5 == 4:
                        print('You open it and theres a single rope bridge\n'
                           'over a fiery pit. There is as hobgoblin staring at you and as you approach him\n'
                            'an ominous voice says Answer the three riddles correctly if you want to cross"')
                    
                        answersCorrect = True
                        #3 riddles and if the player misses even one, they die.
                        for i in riddle:
                            if i == 1:
                                rid = "What is harder to catch the faster you run?"
                                print(rid)
                                ans=input()
                                if ans != "your breath" and ans != "breath":
                                    answersCorrect=False
                                    if answersCorrect==False:
                                        print('         You may cross the bridge\n'
                                        'As you cross the bridge you look behind you and see the hobgoblin cut the rope holding the bridge\n'
                                        '\n                    YOU FALL TO A FIERY DEATH')
                                        quit()
                            elif i == 2:
                                rid = "I speak without a mouth and hear without ears.\n I have no body, but i come alive with wind.\n What am I?"
                                print(rid)
                                ans=input()
                                if ans != "echo" and ans != "an echo":
                                    answersCorrect=False
                                    if answersCorrect==False:
                                        print('         You may cross the bridge\n'
                                            'As you cross the bridge you look behind you and see the hobgoblin cut the rope holding the bridge\n'
                                            '\n                    YOU FALL TO A FIERY DEATH')
                                        quit()
                                    
                            elif i == 3:
                                rid = "What kind of room has no walls or corners?"
                                print(rid)
                                ans=input()
                                if ans != "a mushroom" and ans != "mushroom":
                                    answersCorrect=False
                                    if answersCorrect==False:
                                        print('         You may cross the bridge\n'
                                            'As you cross the bridge you look behind you and see the hobgoblin cut the rope holding the bridge\n'
                                            '\n                    YOU FALL TO A FIERY DEATH')
                                        quit()
                        door6=input('Would you like to continue to the last door? (yes/no) \n')
                        if door6 =='yes':
                            #random death. System chooses a a randum number between 0 and 1 and if the number is 0 the player dies.
                            rand = random.randint(0,1)
                            if rand == 0:
                                print('You are lucky. You survive and gain another gold bar')
                                goldBars += 1
                            else:
                                print("A small needle shoots out of the wall. It's poisonus and stings you on the neck\n"
                                        "\n               !!!!!YOU DIE!!!!!\n")
                            quit()
                            #last door for the door 1, door 3, door 4, then door 6 entryway.
                            if door6 == 'yes':
                                print('As if magical, you see a door open infront of you beckonig you to enter.\n'
                                  'A large voice says "Welcome to the last room. everything here depends on your luck."\n'
                                   'there are two die infront of you. toss them and the number you roll matches \n'
                                   'the system that number will be the amount of times your gold bars is multplied by. if not well...\n'
                                    '\n          !!GOOD LUCK!!' )
                                dice =input('enter "roll" to roll the die:\n')
                                #dice roll where the player says 'roll' and a random number is generated, this is then compared to another random number and if they are the same, win.
                                if PlayerDice == Die: 
                                    print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                                    print('Congratulations, you win')
                                    goldBars += 1
                                    print('You have won', goldBars, 'twenty ounce gold bars.'
                                          'You may leave the castle.')
                                    quit()
                                else:
                                    print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                                    print('Your luck has run out. You die')
                                    quit()
                            else:
                                print("You never had a choice in leaving.\n"
                                       "Thank you for playing but you can't leave alive\n"
                                       "The room your in starts to collapse into itself and it crushes you.\n"
                                       "\nYOU DIE!!")
                                quit()
                    if door4and5 ==5:
                        #dooor 5 is a rock, paper, scissors room. The player chooses between rock, paper, and scissors. the system chooses a random number, and then turns every random number into a differnt choice.
                        print('you enter the door as it closes shut behind you,\n'
                               'the room is rather empty apart from a single chair with a kid swinging his legs.\n'
                               'He screams at you to play rock, paper, scissors with him. You bigrudgingly agree')
                        if RPS == 1:
                                rps = 'scissors'
                        elif RPS == 2:
                                rps = 'rock'
                        elif RPS == 3:
                                rps = 'paper'
                        roundswon = 0
                        roundslost = 0
                        while roundswon <2 and roundslost <2:
                            rPs=input('\n          rock, paper, scissors:\nPlayer: ')

                            while rPs == rps:
                                print('System: ', rps)
                                rPs = input('\n      !!!!same gesture thrown!!!\nRedo: ')

                            if rPs == 'rock' and rps == 'scissors':
                                print('System: ', rps)
                                print('congratulations')
                                goldBars += 1
                                roundswon += 1
                            elif rPs == 'scissors' and rps == 'paper':
                                print('System: ', rps)
                                print('congratulations')
                                goldBars += 1
                                roundswon += 1
                            if rPs == 'paper' and rps == 'rock':
                                print('System: ', rps)
                                print('congratulations')
                                goldBars += 1
                                roundswon += 1
                            if rPs == "rock" and rps == 'paper':
                                print('System: ', rps)
                                print('Sorry, You lose')
                                roundslost += 1
                            if rPs == "paper" and rps == 'scissors':
                                print('System: ', rps)
                                print('Sorry, You lose')
                                roundslost += 1
                            if rPs == "scissors" and rps == 'rock':
                                print('System: ', rps)
                                print('Sorry, You lose')
                                roundslost += 1
                        if roundswon >=2 and roundslost <2:
                            print('congratulations! you won ', roundswon, 'rounds and lost', roundslost, 'rounds\n'
                                    'You win another gold bar')
                            goldBars+= 1
                            #last door to the door 1, door 3, door 5, and door 6 entryway
                            door6= input('would you like to continue?\n (yes\no): \n')
                            rand = random.randint(0,1)
                            if rand == 0:
                                print('You are lucky. You survive and gain another gold bar')
                                goldBars += 1
                            else:
                                print("A small needle shoots out of the wall. It's poisonus and stings you on the neck\n"
                                        "\n               !!!!!YOU DIE!!!!!\n")
                            quit()
                            #door 6 is a dice roll room where the player inouts 'roll' to roll a dice which is generated from a random number and is compared to the system's die which is is also a random genreated list. 
                            if door6 == 'yes':
                                print('As if magical, you see a door open infront of you beckonig you to enter.\n'
                                  'A large voice says "Welcome to the last room. everything here depends on your luck."\n'
                                   'there are two die infront of you. toss them and the number you roll matches \n'
                                   'the system that number will be the amount of times your gold bars is multplied by. if not well...\n'
                                    '\n          !!GOOD LUCK!!' )
                                dice =input('enter "roll" to roll the die:\n')
                                if PlayerDice == Die:
                                    print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                                    print('Congratulations, you win')
                                    goldBars += 1
                                    print('You have won', goldBars, 'twenty ounce gold bars.'
                                          'You may leave the castle.')
                                    quit()
                                else:
                                    print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                                    print('Your luck has run out. You die')
                                    quit()
                            else:
                                print("You never had a choice in leaving.\n"
                                       "Thank you for playing but you can't leave alive\n"
                                       "The room your in starts to collapse into itself and it crushes you.\n"
                                       "\nYOU DIE!!")
                                quit()



                        else:
                            print('         !!!!!!!!you lost!!!!!!\n'
                                'The child walks up to you and throws you into a trap door full of viperss\n'
                                    '           !!!!!!!!!!!YOU DIE!!!!!!!!!!!')

                        
            else:
                print('Loser!', end=' ')
                print(f'The word was {word}.')
            


    elif heads_tails != coin:
        print('\n            WRONG CHOICE\n'
              '              YOU LOSE')
        print('\nThank you for playing. Please head to the nearest exit.\n'
              'you head to the nearest door and take a step only to find yourself falling \n'
              'A mechanical bird flies next you and says\n'
              '\n"THAT WAS A LIE. THE GROUND IS COMING PRETTY QUICKLY"')
        quit()
#second option entryway if the player decides to go through room 2.
#door 2 is a math room where the player is asked a mathematical question.
if door == 2:
    print('\n    !!!!WELCOME!!!!\n'
          'A small elf walks up to you and asks What is pi?')
    Pi = float(input('What is Pi? '))

    if (3> Pi > 4):
        print('\n            WRONG ANSWER\n'
              '              !!YOU LOSE!!')
        print('\nThank you for playing. Please head to the nearest exit.')
        Pi = float(input('What is Pi? '))

    if 3.14 >= Pi <= 3.141592653:
        print('     !!!!!Hooray, you got it right.!!!!!\n'
              'You win a 20 ounce gold bar.\n'
              'You can take it and win the game or continue for a better prize')
        cont =input('yes/no: \n') 
        if cont == 'yes':
            door3and4 = input('pick a door between 3 and 4: ')
            if door3and4 == '3':
                print('\nwelcome to door 3\n'
                   '\nYou have 10 guesses to get the right word\n')

                num_guesses = 10
                word=random.choice(words)
                hidden_word = '*' * len(word)
            
                guess = 1
            
                while guess <= num_guesses and '*' in hidden_word: 
                    print(hidden_word)
                    user_input = input(f'Enter a character (guess no.{guess}): ')
                    if len(user_input) == 1:
                        num_occurrences = word.count(user_input)
                        position = -1
                        for occurrence in range(num_occurrences):
                            position = word.find(user_input, position+1)  
                            hidden_word = hidden_word[:position] + user_input + hidden_word[position+1:]
                        guess += 1
                if not '*' in hidden_word:
                    print('\nWinner!\n'
                      '\nYou won a 20 ounce gold bar.\n'
                      '\nWould you wish to continue? yes/no: \n')
                    goldBars+= 1
                    door6= input()
                    if door6 == 'yes':
                        print('As if magical, you see a door open infront of you beckonig you to enter.\n'
                                  'A large voice says "Welcome to the last room. everything here depends on your luck."\n'
                                   'there are two die infront of you. toss them and the number you roll matches \n'
                                   'the system that number will be the amount of times your gold bars is multplied by. if not well...\n'
                                    '\n          !!GOOD LUCK!!' )
                        dice =input('enter "roll" to roll the die:\n')
                        if PlayerDice == Die:
                            print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                            print('Congratulations, you win')
                            goldBars += 1
                            print('You have won', goldBars, 'twenty ounce gold bars.'
                                          'You may leave the castle.')
                            quit()
                        else:
                            print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                            print('Your luck has run out. You die')
                            quit()
                else:
                    print('Loser!', end=' ')
                    print(f'The word was {word}.')
                    print('You lose, Good luck in your next life')
                    quit()
            if door3and4 == '4':
                print('You open it and theres a single rope bridge\n'
                           'over a fiery pit. There is as hobgoblin staring at you and as you approach him\n'
                            'an ominous voice says Answer the three riddles correctly if you want to cross"')
                    
                answersCorrect = True
                for i in riddle:
                    if i == 1:
                        rid = "What is harder to catch the faster you run?"
                        print(rid)
                        ans=input()
                        if ans != "your breath" and ans != "breath":
                            answersCorrect=False
                            if answersCorrect==False:
                                print('         You may cross the bridge\n'
                                    'As you cross the bridge you look behind you and see the hobgoblin cut the rope holding the bridge\n'
                                    '\n                    YOU FALL TO A FIERY DEATH')
                                quit()
                    elif i == 2:
                        rid = "I speak without a mouth and hear without ears.\n I have no body, but i come alive with wind.\n What am I?"
                        print(rid)
                        ans=input()
                        if ans != "echo" and ans != "an echo":
                            answersCorrect=False
                            if answersCorrect==False:
                                print('         You may cross the bridge\n'
                                    'As you cross the bridge you look behind you and see the hobgoblin cut the rope holding the bridge\n'
                                    '\n                    YOU FALL TO A FIERY DEATH')
                                quit()         
                    elif i == 3:
                        rid = "What kind of room has no walls or corners?"
                        print(rid)
                        ans=input()
                        if ans !='mushroom' and ans != 'a mushroom':
                            answersCorrect==False
                            if answersCorrect==False:
                                print('         You may cross the bridge\n'
                                    'As you cross the bridge you look behind you and see the hobgoblin cut the rope holding the bridge\n'
                                    '\n                    YOU FALL TO A FIERY DEATH')
                                quit()
                print('Congratulations. You win a 20 ounce gold bar.')
                door5=input('Would you like to continue to the next door? (yes/no)\n')
                if door5=='yes':
                        print('you enter the door as it closes shut behind you,\n'
                               'the room is rather empty apart from a single chair with a kid swinging his legs.\n'
                               'He screams at you to play rock, paper, scissors with him. You bigrudgingly agree')
                        if RPS == 1:
                                rps = 'scissors'
                        elif RPS == 2:
                                rps = 'rock'
                        elif RPS == 3:
                                rps = 'paper'
                        roundswon = 0
                        roundslost = 0
                        while roundswon <2 and roundslost <2:
                            rPs=input('\n          rock, paper, scissors:\nPlayer: ')

                            while rPs == rps:
                                print('System: ', rps)
                                rPs = input('\n      !!!!same gesture thrown!!!\nRedo: ')

                            if rPs == 'rock' and rps == 'scissors':
                                print('System: ', rps)
                                print('congratulations')
                                goldBars += 1
                                roundswon += 1
                            elif rPs == 'scissors' and rps == 'paper':
                                print('System: ', rps)
                                print('congratulations')
                                goldBars += 1
                                roundswon += 1
                            if rPs == 'paper' and rps == 'rock':
                                print('System: ', rps)
                                print('congratulations')
                                goldBars += 1
                                roundswon += 1
                            if rPs == "rock" and rps == 'paper':
                                print('System: ', rps)
                                print('Sorry, You lose')
                                roundslost += 1
                            if rPs == "paper" and rps == 'scissors':
                                print('System: ', rps)
                                print('Sorry, You lose')
                                roundslost += 1
                            if rPs == "scissors" and rps == 'rock':
                                print('System: ', rps)
                                print('Sorry, You lose')
                                roundslost += 1
                        if roundswon >=2 and roundslost <2:
                            print('congratulations! you won ', roundswon, 'rounds and lost', roundslost, 'rounds\n'
                                    'You win another gold bar')
                            goldBars+= 1
                            door6= input('would you like to continue?\n (yes/no): \n')
                            rand = random.randint(0,1)
                            if rand == 0:
                                print('You are lucky. You survive and gain another gold bar')
                                goldBars += 1
                            else:
                                print("A small needle shoots out of the wall. It's poisonus and stings you on the neck\n"
                                        "\n               !!!!!YOU DIE!!!!!\n")
                            quit()
                            if door6 == 'yes':
                                print('As if magical, you see a door open infront of you beckonig you to enter.\n'
                                  'A large voice says "Welcome to the last room. everything here depends on your luck."\n'
                                   'there are two die infront of you. toss them and the number you roll matches \n'
                                   'the system that number will be the amount of times your gold bars is multplied by. if not well...\n'
                                    '\n          !!GOOD LUCK!!' )
                                dice =input('enter "roll" to roll the die:\n')
                                if PlayerDice == Die:
                                    print(f'You rolled a {PlayerDice}, and the system rolled a {Die}')
                                    print('Congratulations, you win')
                                    goldBars += 1
                                    print('You have won', goldBars, 'twenty ounce gold bars.'
                                          'You may leave the castle.')
                                    quit()
                else:
                    print("That was a trick question, you can't leave.\n !!!YOU ARE DEAD!!!")
                    quit()
        else:
            print('Oh my god. that was a very dumb choice.\n'
                  'YOU CANNOT LEAVE.'
                  'you have 2 seconds before you die from the mist that is filling this room\n'
                  '      GOODBYE!!')
            
        
        
    