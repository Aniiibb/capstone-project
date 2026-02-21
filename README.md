This project is a command line mathematics quiz game built for children, using Python.
It is designed to take the user's choice of the amount of rounds, and the difficulty of the quiz they will be playing.
After doing so, the game generates random arithmetic questions based on the user's difficulty level.
It also tracks the player's score.
The game continues running until the user chooses to quit.

How difficulty works:
There are 3 levels: Easy, Medium, Difficult
Each level determines:
-The max value used in generating questions
-The list of operators that are allowed to be used
-Special handling for multiplication and division to maintain mentally solvable questions (this is a kid's game after all!)
-Multiplication is controlled by keeping the second number within the range of 1-10
-Division is controlled to produce whole number answers only

How to run the program:
-Python 3 downloaded on your machine
-Download the repository
-Open terminal in this project's directory
-Run "python main_programme.py" 
-Play the game!