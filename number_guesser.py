import random


def choose_difficulty():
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
    name = input("What is your name, seeker? ").strip() or "Player"
    max_value, max_attempts = choose_difficulty()
    number_to_guess = random.randint(1, max_value)
    attempts = 0
    score = 1000
    used_clue = False

    print(f"\nWelcome, {name}. You are on a treasure hunt through numbers.")
    print(f"I have hidden a number between 1 and {max_value}. Find it before your {max_attempts} attempts run out.")
    print("Every guess changes the weather around you. Use hints wisely.")

    while attempts < max_attempts:
        print(f"\nAttempt {attempts + 1} of {max_attempts}. Score: {score}")
        try:
            guess = int(input("Enter your guess: "))
            if guess < 1 or guess > max_value:
                print(f"Your guess must be between 1 and {max_value}.")
                continue

            attempts += 1
            distance = abs(number_to_guess - guess)
            hint = temperature_hint(distance)

            if guess == number_to_guess:
                bonus = max(0, 200 - attempts * 10)
                score += bonus
                print(f"\nCongratulations, {name}! You uncovered the number in {attempts} attempts.")
                print(f"Final score: {score} (+{bonus} bonus)")
                break

            if guess < number_to_guess:
                print("The number is higher.")
            else:
                print("The number is lower.")

            print(f"Hint: {hint}.")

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

            score -= max(5, distance // 2)

        except ValueError:
            print("Please enter a valid whole number.")

    else:
        print(f"\nOut of attempts! The hidden number was {number_to_guess}.")
        print(f"Final score: {score}")


if __name__ == "__main__":
    guess_number()