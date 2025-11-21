import random

def generate_question():
    # Randomly select two numbers and an operation
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operation = random.choice(["+", "-", "*", "/"])

    if operation == "+":
        answer = num1 + num2
    elif operation == "-":
        answer = num1 - num2
    elif operation == "*":
        answer = num1 * num2
    elif operation == "/":
        # Ensure no division by zero
        num2 = random.randint(1, 10)
        answer = num1 / num2
        answer = round(answer, 2)  # Round to 2 decimal places

    return num1, num2, operation, answer
def calculator_game():
    print("Welcome to the Calculator Game!")
    score = 0
    total_questions = 5  # You can change the number of questions

    for i in range(total_questions):
        num1, num2, operation, correct_answer = generate_question()

        # Ask the user for the answer
        user_answer = input(f"Question {i + 1}: What is {num1} {operation} {num2}? ")

        # Check if the user's answer is correct
        try:
            user_answer = float(user_answer)
            if user_answer == correct_answer:
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! The correct answer was {correct_answer}.")
        except ValueError:
            print("Please enter a valid number.")

    print(f"\nGame over! Your final score is {score}/{total_questions}.")

# Start the game
calculator_game()

