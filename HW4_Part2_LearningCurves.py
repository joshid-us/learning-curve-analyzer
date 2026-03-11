##########################################################################
# Program Filename: HW4_Part2_LearningCurves.py
# Author: Joshitha Davilluru
# Date: 23 Feb 2026
# Description:
#   This program builds a learning curve using y = k * (x ** n), where:
#     y = cycle time, k = first cycle time, x = cycle number, n = slope (< 0)
#   The program prints the cycle number and cycle time each iteration until
#   the cycle time is <= the goal time. It also reports the learning percent.
#
# Input:
#   - GOAL cycle time in minutes (numeric, > 0)
#   - FIRST cycle time in minutes (numeric, > 0)
#   - slope n (numeric, < 0)
#
# Output:
#   - Cycle: <cycle_number> <cycle_time>
#   - Goal achieved message + learning percent
##########################################################################

def get_numeric_float(prompt):
    """Keep asking until the user enters a numeric float."""
    while True:
        user_input = input(prompt)
        try:
            return float(user_input)
        except ValueError:
            print("Your input is not a number. Try again!")


def get_positive_float(prompt):
    """Keep asking until the user enters a numeric float > 0."""
    while True:
        value = get_numeric_float(prompt)
        if value > 0:
            return value
        print("Your input must be greater than 0. Try again!")


def get_negative_float(prompt):
    """Keep asking until the user enters a numeric float < 0."""
    while True:
        value = get_numeric_float(prompt)
        if value < 0:
            return value
        print("Your input must be less than 0. Try again!")


def print_cycle(cycle_num, cycle_time):
    """Print one cycle line in the assignment-style format."""
    print(f"Cycle: {cycle_num}  {cycle_time:.3f}")


def user_wants_to_continue():
    """Ask user whether to continue after 100 cycles; True to continue, False to quit."""
    print("100 cycles have been checked!")
    choice = input('Do you want to continue? Enter "n" to quit. ').strip().lower()
    if choice == "n":
        return False
    return True


def main():
    # Inputs (with required validation)
    goal_time = get_positive_float("Enter the GOAL cycle time in minutes: ")
    first_time = get_positive_float("Enter the FIRST cycle time in minutes: ")
    slope_n = get_negative_float("Enter the slope as a number less than 0: ")

    # Check: first cycle time must be greater than goal cycle time
    if first_time <= goal_time:
        print("Your GOAL cycle time must be less than your FIRST cycle time.")
        print("Start over and try again!")
        return

    # Loop through cycles
    cycle = 1
    while True:
        cycle_time = first_time * (cycle ** slope_n)
        print_cycle(cycle, cycle_time)

        # Goal check
        if cycle_time <= goal_time:
            learning_percent = (2 ** slope_n) * 100
            print("The desired cycle time has been achieved!")
            print(f"The learning percent is {learning_percent:.1f}%")
            break

        # 100-cycle check
        if cycle == 100:
            if not user_wants_to_continue():
                break

        cycle += 1


if __name__ == "__main__":
    main()