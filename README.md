# Who-wants-to-be-a-Millionaire-game using python :

A simple command-line quiz game (using python), inspired by the famous TV show "Kaun Banega Crorepati". 
The game asks Multiple choice general knowledge questions and player can only answer as A,B,C,D (four options) or Q for quit and "SKIP" to skip the question. Answer is then verified and prize money displayed. 

# FEATURES:

1. 10 general knowledge multiple choice questions
2. Random question order (using the random module) i.e. questions are shuffled so that every game is different
3. Prize money displayed after every answer
4. Input Validation (accepts only valid inputs. If invalid input entered, asks the player to enter again) using while loop
5. Player can skip any question using "SKIP"
6. Player can quit the game whenever they want by entering "Q"
7. Game summary is provided at end. After every game, the following statsitics are shown :
    (i)    Prizes won
   (ii)    Correct answers
   (iii)   Incorrect anwsers
   (iv)    Accuracy percentage
9. Play again option without having to start the program again (using while loop and calling the function )
10. 2 second delay before displaying the result (using time module)
11. Clears the screen after every game (using os module)

# Sample Gameplay :

Question 1/10
Who was the second President of India ?
A. K.R. Narayanan
B. Dr. Rajendra Prasad
C. Dr. Zakir Husain
D. Dr. Sarvepalli Radhakrishnan 
Enter your answer (A/B/C/D) = D
Checking answer....
----- CORRECT ANSWER -----

You won 1000 rupees


    
   