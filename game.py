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

