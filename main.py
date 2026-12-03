########################################################
# Task: slot game
# Author: -->Yaya Edwards<--
# Date: -->Dec 6 2026<--
# Filename: slot_machine.py
# Folder: CS161_Final_Yaya-Edwards
########################################################

import random

MAX_LINE = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8,
}

symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
}

def check_winnings( columns, lines, bet, values):
    winnings = 0
    winnings_lines = []

    for line in range(lines):
        symbol = columns[0][line]

        for column in columns:
            symbol_check = column[line]
            if symbol != symbol_check:
                break

        else:
            winnings += values[symbol] * bet
            winnings_lines.append(line + 1)

    return winnings, winnings_lines


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []

    for symbol, symbol_counts in symbols.items():

        for _ in range(symbol_counts):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]

        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns


def print_slots_spins(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()


def deposit():
    while True:
        amount = input(f"How much would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)

            if amount > 0:
                break
            else:
                print("Sorry, you can't deposit zero, try again. $")
        else:
            print("Sorry, not a valid input, try again. $")
    return amount


def get_number_of_slots():
    while True:
        print()
        lines = input(F"How many lines would you like to bet on 1-{MAX_LINE}? ")

        if lines.isdigit():
            lines = int(lines)

            if 1 <= lines <= MAX_LINE:
                break
            else:
                print("Must be a number a valid number of lines, try again. ")
        else:
            print("Sorry, you can't bet on zero slots try again. ")

    return lines


def get_bet():
    while True:

        amount = input(f"How much would you like to bet? $")

        if amount.isdigit():
            amount = int(amount)

            if not MIN_BET <= amount <= MAX_BET:
                print(f"Sorry, must bet between ${MIN_BET} - ${MAX_BET} ")
                print()

            else:
                break
        else:
            print("Sorry, not a valid input, try again. $")
            print()

    return amount

def spin(balance):
    lines = get_number_of_slots()

    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print(f"Sorry, you do not have enough money to bet that amount, you currently have ${balance}")
            print()

        else:
            break

    print(f"You bet ${bet} on {lines} lines. Total bet is ${total_bet}")
    print()

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slots_spins(slots)
    winnings, winnings_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"you win ${winnings}.")
    print(f"you won on lines: {winnings_lines}")
    print()
    return winnings - total_bet

def main():
     balance = deposit()

     while True:
         print(f"Your current balance is ${balance}")
         answer = input("Press enter to continue or (Q to quit). ").upper()

         if answer == "Q":
             print("Thanks for playing!")
             print(f"You left with ${balance}")
             break
         balance += spin(balance)

         if balance <= 0:
             print("Sorry, you lost and have $0")

             play_again = input("Would you like to play again? (Y/N) ").upper()
             print()

             if play_again == "Y":
                 main()
             else:
                print("Thanks for playing!")
                print(f"You left with ${balance}")
             break
main()
