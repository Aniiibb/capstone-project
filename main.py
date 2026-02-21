#################################
# Children's Math Learning Game #
#################################
import random


"""
Prompts the user to select the number of rounds for the session
This function:
-Validates that the number entered is a positive integer
-Continues to retry to get a valid input.
-Returns the amount of rounds entered by the user, in integer form
"""


def choose_rounds():
    allowed_rounds = [5, 10, 15]
    while True:
        print("How many rounds would you like to play?")
        print("Options: 5, 10, 15 ")
        rounds = input("Please enter the amount of rounds to play: ")

        if rounds.isdigit():
            if int(rounds) in allowed_rounds:
                return int(rounds)
            else:
                print("######################################################")
                print("INVALID INPUT")
        else:
            print("######################################################")
            print("INVALID INPUT. Enter a valid number. ")


"""
Prompts the user to select difficulty level
This function:
-Based on the user's choice, will determine the maximum value to be used for question generation
-Based on the user's choice, will determine the list of operators that will be used
-Ensures only the valid inputs are accepted, otherwise will continue to retry
-Returns max_val, and operators list
"""


def choose_difficulty():
    while True:
        print("######################################################")
        print("Difficulty Levels\n1: Easy\n2: Medium\n3: Hard")
        difficulty = input("Please enter your difficulty: ")
        if difficulty == "1":
            return 10, ["+", "-"]
        elif difficulty == "2":
            return 20, ["+", "-", "*"]
        elif difficulty == "3":
            return 50, ["+", "-", "*", "/"]
        else:
            print("Invalid! Please enter a valid choice. ")


"""
Generates a random question based on the difficulty chosen by user.
This function:
-Randomly selects operator from the list of allowed operators
-Generates appropriate numbers for each equation.
-Special handling for:
----Multiplication: Second number generated is bound from 1-10
----Division: Guarantees whole number answers only
Returns: 
-question: formatted arithmetic question in string form
-answer: the correct answer to the question
"""


def generate_question(max_value, operators):
    # Easy
    operator = random.choice(operators)
    if operator == "*":
        num1 = random.randint(1, max_value)
        num2 = random.randint(1, 10)

    elif operator == "/":
        divisor = random.randint(1, 10)
        result = random.randint(1, max_value // 2)
        num1 = divisor * result
        num2 = divisor

    else:
        num1 = random.randint(1, max_value)
        num2 = random.randint(1, max_value)

    if operator == "-" and num1 < num2:
        num1, num2 = num2, num1

    question = str(num1) + operator + str(num2) + "= "

    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    elif operator == "*":
        answer = num1 * num2
    else:
        answer = num1 // num2

    return question, answer


"""
Executes one game session.
This function:
-Gets the amount of rounds
-Gets the difficulty the game will be played at
-Iterates through each round:
----Generates a question
----Gets the user's inputted answer
----Compares the user's answer to the correct answer
----Updates the score accordingly
-Finally, displays the user's score.
"""


def run_game():
    score = 0
    rounds = choose_rounds()
    max_val, operators = choose_difficulty()
    print("######################################################")
    print("Welcome To The Learning Game!")
    print("If you'd like to quit, type 'quit'.")
    for i in range(1, rounds+1):
        print("######################################################")
        print("Round", i, "of", rounds)
        question, answer = generate_question(max_val, operators)
        user_answer = int(input(question))
        if user_answer == answer:
            score += 1
    print("Your score was:", score, "out of", rounds, "!")
    print("Try again and do better!")


"""
Controls the overall execution of the programme.
This function:
-Repeatedly runs game sessions.
-Prompts the user at the end of every session if they would like to quit
----Checks for input validation after prompting
-Terminates the program if user wants to quit.
"""


def main_programme():
    while True:
        run_game()
        while True:
            ask_quit = input(
                "Would you like to quit? (Yes/No): ").strip().lower()
            if ask_quit == 'yes':
                print("######################################################")
                print("Thank you for playing!")
                return
            if ask_quit == "no":
                print("######################################################")
                break
            else:
                print("######################################################")
                print("INVALID RESPONSE! ")


main_programme()
