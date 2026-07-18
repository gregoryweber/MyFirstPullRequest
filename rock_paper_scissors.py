"""Rock, Paper, Scissors — the computer learns to exploit your habits.

Each round the computer secretly picks a move, then asks for yours.
It remembers how often you have played each move and picks whichever
move scores best against your historical tendencies.
"""

import random

CHOICES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}  # key beats value
BEATEN_BY = {loser: winner for winner, loser in BEATS.items()}


def computer_choice(counts):
    """Pick the move with the best expected outcome against the human's history."""
    if not any(counts.values()):
        return random.choice(CHOICES)

    def score(move):
        return counts[BEATS[move]] - counts[BEATEN_BY[move]]

    best = max(score(move) for move in CHOICES)
    return random.choice([move for move in CHOICES if score(move) == best])


def human_choice():
    """Ask until the human enters a valid move or 'quit'."""
    while True:
        answer = input("Your move (rock/paper/scissors/quit): ").strip().lower()
        if answer in CHOICES or answer == "quit":
            return answer
        print("Sorry, I didn't understand that. Please try again.")


def play():
    counts = dict.fromkeys(CHOICES, 0)
    rounds = human_wins = 0

    while True:
        computer = computer_choice(counts)
        human = human_choice()
        if human == "quit":
            break

        rounds += 1
        counts[human] += 1
        print(f"I chose {computer}.", end=" ")
        if human == computer:
            print("It's a draw.")
        elif BEATS[human] == computer:
            human_wins += 1
            print("You win!")
        else:
            print("I win!")

    print(f"\nGames played: {rounds}. You won {human_wins}.")


if __name__ == "__main__":
    play()
