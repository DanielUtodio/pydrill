import random

def guess():
    maxAttempts = 10
    score = 0
    randomNum = random.randint(1, 10)
    print(randomNum)

    for a in range(maxAttempts):
        playerGuess = int(input("take your best guess: "))
        if type(playerGuess) != int:
            print("input a valid number")
            return
        
        if playerGuess < randomNum:
            print("hint: go higher")
        elif playerGuess > randomNum:
            print("hint: go lower")

        print(f"attempt {a + 1}/{maxAttempts}")
        if playerGuess == randomNum:
            score += 1
            print(f"you guessed correctly, your score: {score}/{maxAttempts}")
        else: print(f"try again, your score: {score}/{maxAttempts}")


guess()