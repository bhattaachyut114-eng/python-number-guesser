import random

# Print a welcome message and explain the game.
print("Welcome to the Number Guesser Game!")
print("In this game, you will try to guess a hidden number within a certain range.")


def choose_difficulty():
    # Ask the player to choose a difficulty level and return the range and number of attempts.
    print("Choose a difficulty level:")
    print("  1) Explorer (1-50, 12 attempts)")
    print("  2) Adventurer (1-100, 10 attempts)")
    print("  3) Master Seeker (1-200, 8 attempts)")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == "1":
            return 50, 12
        if choice == "2":
            return 100, 10
        if choice == "3":
            return 200, 8
        print("Please choose 1, 2 or 3.")


def temperature_hint(distance):
    # Convert the numerical distance from the target into a descriptive hint.
    if distance == 0:
        return "Perfect hit!"
    if distance <= 3:
        return "Scorching hot"
    if distance <= 7:
        return "Very warm"
    if distance <= 15:
        return "Warm"
    if distance <= 30:
        return "Cool"
    return "Freezing cold"


def guess_number():
    # Collect the player's name and initialize the game state.
    name = input("What is your name, seeker? ").strip() or "Player"
    max_value, max_attempts = choose_difficulty()
    number_to_guess = random.randint(1, max_value)
    attempts = 0
    score = 1000
    used_clue = False

    # Explain the game objective and the number range.
    print(f"\nWelcome, {name}. You are on a treasure hunt through numbers.")
    print(f"I have hidden a number between 1 and {max_value}. Find it before your {max_attempts} attempts run out.")
    print("Every guess changes the weather around you. Use hints wisely.")

    while attempts < max_attempts:
        # Show progress and request the next guess.
        print(f"\nAttempt {attempts + 1} of {max_attempts}. Score: {score}")
        try:
            guess = int(input("Enter your guess: "))
            if guess < 1 or guess > max_value:
                print(f"Your guess must be between 1 and {max_value}.")
                continue

            # Count the attempt and calculate how close the guess is.
            attempts += 1
            distance = abs(number_to_guess - guess)
            hint = temperature_hint(distance)

            # If the player guesses correctly, award bonus points and end the game.
            if guess == number_to_guess:
                bonus = max(0, 200 - attempts * 10)
                score += bonus
                print(f"\nCongratulations, {name}! You uncovered the number in {attempts} attempts.")
                print(f"Final score: {score} (+{bonus} bonus)")
                break

            # Give a directional clue based on whether the guess was too low or too high.
            if guess < number_to_guess:
                print("The number is higher.")
            else:
                print("The number is lower.")

            # Show the temperature hint to help the player narrow down the number.
            print(f"Hint: {hint}.")

            # Offer an optional special clue after a few attempts, with a score penalty.
            if not used_clue and attempts >= 3:
                print("Type 'clue' for a special hint at a 150-point penalty.")

            if attempts >= 3 and not used_clue:
                extra = input("Need a clue? (yes/no): ").strip().lower()
                if extra in {"yes", "y", "clue"}:
                    used_clue = True
                    score -= 150
                    parity = "even" if number_to_guess % 2 == 0 else "odd"
                    quadrant = ((number_to_guess - 1) // (max_value // 4 + 1)) + 1
                    print(f"Special clue: The hidden number is {parity} and in quadrant {quadrant}.")

            # Reduce score based on how far away the guess was.
            score -= max(5, distance // 2)

        except ValueError:
            # Handle invalid input that cannot be converted to an integer.
            print("Please enter a valid whole number.")

    else:
        # If the loop completes without a correct guess, show the hidden number.
        print(f"\nOut of attempts! The hidden number was {number_to_guess}.")
        print(f"Final score: {score}")


if __name__ == "__main__":
    # Start the game when the script is executed directly.
    guess_number()
