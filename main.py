# Who wants to be a Millionare Game using Python

import os
import time 
import random

def play_game():
    print("\n---------------\nWho wants to be a Millionare ?\n---------------\n")

    # List of questions
    questions = [ ["What is the capital of Denmark ?","Beijing","Copenhagen","Edinburgh","Paris","B"],
    ["Who was the second President of India ?","K.R. Narayanan","Dr. Rajendra Prasad","Dr. Zakir Husain","Dr. Sarvepalli Radhakrishnan ","D"],
    ["Which animal has fingerprints similar to human ?","Dog","Cat","Koala","Monkey","C"],      
    ["Which is the currency of United Kingdom","Pound sterling","Yen","Euro","Dollar","A"],
    ["Which country invented French Fries ?","Japan","France","Belgium","Italy","C"],
    ["Which state is the leading producer of Makhana (Fox Nuts) in India as of 2026?","Madhya Pradesh","Bihar","Jharkhand","Andhra Pradesh","B"],
    ["Which state became the first to establish a national AI research institution at GIFT City?","Uttar Pradesh","Karnataka","Tamil Nadu","Gujarat","D"],
    ["What is the capital of Australia","Sydney","Melbourne","Canberra","Brisbane","C"],
    ["Which is the smallest state in India by area ?","Goa","Sikkim","Mizoram","Tripura","A"],
    ["What is the study of human body called ?","Zoology","Botany","Anatomy","Ornithology","C"],
    ]


    prizes = [1000,2000,3200,5000,10000,12500,15000,18000,21500,25000,32000,40000,50000]

    i=0
    won = 0
    correct = 0   # to find no. of correct and Incorrect ques at last
    attempted = 0

    # Using random Module to shuffle questions so that every game is different
    random.shuffle(questions) 

    for q in questions:     # printing each question with four options
        print(f"\nQuestion {i+1}/{len(questions)}")
        print(q[0])
        print(f"A. {q[1]}")
        print(f"B. {q[2]}")
        print(f"C. {q[3]}")
        print(f"D. {q[4]}")

        # checking whether the answer is correct or not
        while True:
            x = input("Enter your answer (A/B/C/D) = ").upper().strip() 
            if x in ["A","B","C","D","Q","SKIP"]:    # case where user enters a character other than these
                break
            print("--- Invalid Input. Please enter only A,B,C,D,Q or SKIP") 
      
        print("Checking answer....")    
        time.sleep(2)                     # Time delay for 2 seconds

        if q[5] == x:
            print("----- CORRECT ANSWER -----")
            correct += 1
            attempted += 1
            won = prizes[i]
            print(f"\nYou won {won} rupees")

        # Enter "Q" to quit the game
        elif x == "Q":
            print("You quit the game")
            print(f"\nYou won {won} rupees")
            break   
        
        elif x == "SKIP":           # if user wants to skip any question and continue the game
            print("You skipped this question")
            i+=1
            continue

        else:

            attempted += 1
            if i==0:  
            #Case where the User answers 1st ques incoorectly and no prize won
                print(f"----- INCORRECT ANSWER -----\nThe correct answer was {q[5]}")
                print("You won 0 rupees ")
                break

            else: 
  
                print(f"----- INCORRECT ANSWER -----\nThe correct answer was {q[5]}")
                print("Better luck next time")
                print(f"You won = {prizes[i-1]} rupees")  
                break 
        
        i =i+1

    if attempted > 0:
        accuracy = (correct/attempted)*100
    else:
        accuracy = 0

    incorrect  = attempted - correct

    print("="*10)
    print("Game Summary")    # Providing a game summary at end of game
    print("="*10)

    print(f"\nYou won {won} rupees")
    print(f"Correct answers = {correct}\nIncorrect answers = {incorrect}")
    print(f"Accuracy = {accuracy:.2f}%")


# If someone wants to play the game again
while True:  
    play_game()

    again = input("\nDo you want to play again? (Y/N) = ").upper().strip()
    if again != "Y": 
        print("Alright! Thanks for playing ! ")
        break

os.system("cls")
