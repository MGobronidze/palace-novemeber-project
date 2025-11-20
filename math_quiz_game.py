import random

print("Welcome to Math Quiz Game!")

while True:   
    score = 0

    for i in range(5):    
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        correct = a + b

        answer = int(input(f"{i+1}) guess the answer {a} + {b}? "))

        if answer == correct:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect, correct answer is {correct}")

    print(f"\n Your score is: {score}/5")

    again = input("\nPlay again? (yes/no): ")
    if again.lower() != "yes":
        break

print("Thank You for the game!")

