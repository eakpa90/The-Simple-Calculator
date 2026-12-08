"""A robust, standard-library-only terminal calculator."""

import math
import operator
import sys


OPERATIONS = {
    "add": ("addition", operator.add),
    "sub": ("subtraction", operator.sub),
    "mul": ("multiplication", operator.mul),
    "div": ("division", operator.truediv),
}


def show_help():
    """Print the commands and their expected arguments."""
    print(
        """
Commands:
  add <a> <b>   Add two numbers
  sub <a> <b>   Subtract b from a
  mul <a> <b>   Multiply two numbers
  div <a> <b>   Divide a by b
  help          Show this help message
  quit          Exit the calculator

Examples:
  add 10 4
  mul 3 7
  add -10 -5
""".strip()
    )


def parse_number(value):
    """Parse a number and reject non-finite values such as nan and inf."""
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("Please enter finite numbers (not nan or infinity).")
    return number


def format_number(number):
    """Avoid displaying whole-number results with an unnecessary .0."""
    if number == 0:
        return "0"
    if number.is_integer():
        return str(int(number))
    return str(number)


def calculate(command, first, second):
    """Run one of the supported operations."""
    if command == "div" and second == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return OPERATIONS[command][1](first, second)


def process_command(line):
    """Validate and execute a command; return False when the user quits."""
    parts = line.strip().split()

    if not parts:
        return True

    command = parts[0].lower()

    if command == "quit":
        if len(parts) != 1:
            print("Error: 'quit' takes no arguments.")
            return True
        print("Goodbye! Thanks for using the calculator.")
        return False

    if command == "help":
        if len(parts) != 1:
            print("Error: 'help' takes no arguments.")
            return True
        show_help()
        return True

    if command not in OPERATIONS:
        print(f"Error: Unknown command '{parts[0]}'. Type 'help' to see supported commands.")
        return True

    if len(parts) != 3:
        print(
            f"Error: '{command}' expects exactly 2 numbers. "
            f"Usage: {command} <a> <b>"
        )
        return True

    try:
        first = parse_number(parts[1])
        second = parse_number(parts[2])
        result = calculate(command, first, second)
        print(f"✦ Result: {format_number(result)}")
    except ValueError as error:
        print(f"Error: Invalid number. {error}")
    except ZeroDivisionError as error:
        print(f"Error: {error}")
    except OverflowError:
        print("Error: The result is too large to represent.")
    return True


def main():
    """Run the read-evaluate-print loop until quit or end-of-input."""
    print("Terminal Calculator — type 'help' for commands, 'quit' to exit.")
    while True:
        try:
            line = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not process_command(line):
            break


if __name__ == "__main__":
    main()
