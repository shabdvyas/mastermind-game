#!/usr/bin/env python3
"""Mastermind — crack the secret 4-colour code in 10 guesses.

Features: random secret code (duplicates allowed), Bulls (right colour,
right place) and Cows (right colour, wrong place) feedback, 10 attempts,
guess history, replayable with a fixed seed.
Run:  python3 mastermind_game.py
"""
import argparse
import random
import sys
from collections import Counter

COLORS = ["R", "G", "B", "Y", "O", "P"]
NAMES = {"R": "Red", "G": "Green", "B": "Blue", "Y": "Yellow", "O": "Orange", "P": "Purple"}
MAX_ATTEMPTS = 10
CODE_LEN = 4


def score(secret, guess):
    bulls = sum(s == g for s, g in zip(secret, guess))
    common = sum((Counter(secret) & Counter(guess)).values())
    return bulls, common - bulls


def main():
    parser = argparse.ArgumentParser(description="Mastermind — crack the 4-colour secret code in 10 guesses.")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for a fixed secret code")
    args = parser.parse_args()
    if args.seed is not None:
        random.seed(args.seed)
    secret = [random.choice(COLORS) for _ in range(CODE_LEN)]
    print("=== MASTERMIND ===")
    print("Colours: R=Red, G=Green, B=Blue, Y=Yellow, O=Orange, P=Purple.")
    print(f"Guess the {CODE_LEN}-colour code in {MAX_ATTEMPTS} tries, e.g. 'R G B Y'.")
    print("● Bulls = right colour, right place. ○ Cows = right colour, wrong place.")
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            raw = input(f"\nGuess {attempt}/{MAX_ATTEMPTS}: ").strip().upper()
        except (EOFError, KeyboardInterrupt):
            print("\nGame aborted.")
            return
        if raw in ("Q", "QUIT"):
            print(f"The secret code was: {' '.join(secret)}")
            return
        guess = raw.replace(",", " ").split()
        if len(guess) != CODE_LEN or any(g not in COLORS for g in guess):
            print(f"Enter {CODE_LEN} colours from {', '.join(COLORS)}, e.g. 'R G B Y'.")
            continue
        bulls, cows = score(secret, guess)
        print(f"{' '.join(guess)}  →  ● {bulls} Bulls, ○ {cows} Cows")
        if bulls == CODE_LEN:
            print(f"\n🏆 Code cracked in {attempt} {'try' if attempt == 1 else 'tries'}! You win!")
            return
    print(f"\n💀 Out of guesses! The secret code was: {' '.join(NAMES[c] for c in secret)}")


if __name__ == "__main__":
    main()
