# Number Guesser Adventure

Number Guesser Adventure is an interactive, Python-based guessing game where players embark on a numerical treasure hunt. Choose your difficulty, follow dynamic hot/cold hints, and maximize your score through strategic guessing and efficient play.

## Features

- **Multiple Difficulty Levels**:
  - Explorer: 1–50 range, 12 attempts
  - Adventurer: 1–100 range, 10 attempts
  - Master Seeker: 1–200 range, 8 attempts
- **Dynamic Hint System**: Temperature‑based feedback such as Scorching hot, Warm, or Freezing cold to indicate how close your guess is.
- **Scoring Mechanism**: Start with 1000 points. Earn bonuses for early success and lose points based on guess distance or optional clue usage.
- **Optional Special Clue**: After 3 attempts, request a parity (odd/even) and quadrant hint at a 150‑point penalty.
- **Interactive Feedback**: Directional guidance (higher/lower) and clear attempt tracking throughout the game.

## How to Play

1. **Launch the Game**: Run the script and enter your name (or proceed with the default "Player").
2. **Choose a Difficulty**: Select one of the three levels, each with its own range and attempt limit.
3. **Start Guessing**: Enter integer guesses within the specified range.
4. **Use Hints Strategically**: Receive temperature-based and directional hints after each guess.
5. **Request a Special Clue (Optional)**: After 3 attempts, you may choose to reveal parity and quadrant at a score cost.
6. **Win or Reveal**: Guess the number within the attempt limit to earn bonus points, or see the correct number if you run out.

## Requirements

- Python 3.x
- No external libraries required (uses Python's built-in `random` module)

## Running the Game

```bash
python number_guesser.py
```

## Example Gameplay

```
Welcome to the Number Guesser Game!
In this game, you will try to guess a hidden number within a certain range.
What is your name, seeker? Alice
Choose a difficulty level:
  1) Explorer (1-50, 12 attempts)
  2) Adventurer (1-100, 10 attempts)
  3) Master Seeker (1-200, 8 attempts)
Enter 1, 2, or 3: 2

Welcome, Alice. You are on a treasure hunt through numbers.
I have hidden a number between 1 and 100. Find it before your 10 attempts run out.
Every guess changes the weather around you. Use hints wisely.

Attempt 1 of 10. Score: 1000
Enter your guess: 50
The number is lower.
Hint: Warm.
...
```

## License

This project is released under the MIT License.