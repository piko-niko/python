import random


while True:
    amount_guesses =0
    secret = random.randint(1, 100)
    while True:
        answer = int(input("guess a number between 1 and 100 "))
        amount_guesses +=1

        if answer == secret:
            if amount_guesses ==1:
                print("you got it on the first try!")
            else:
                print(f"congrats! you guessed it in {amount_guesses} tries!")
            break

        elif answer > 100 or answer < 1:    
            print("the guess must be between 1 and a hundred ")
        elif answer > secret:
            print("your guess is too high ")
        elif answer < secret:
            print("your guess is too low ")
        if amount_guesses == 7:
                print("you have guessed more than 7 times and lost the game")
                print(f"the secret number was {secret}")
                break   
    question = input("do you want to play again? yes or no? ")
    while question != "yes" and question != "no":
        print("please type yes or no")
        question = input("do you want to play again? yes or no? ")

    if question == "no":
            break