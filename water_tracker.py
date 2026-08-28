"""
Water Intake Tracker - A Console-Based Hydration Monitoring Application
"""

from datetime import datetime

# ---------------------- Constants ----------------------
MIN_INTAKE_ML = 0            # lowest allowable logged amount
MAX_SINGLE_ENTRY_ML = 2000   # maximum reasonable amount per single log entry
DEFAULT_CUP_SIZE_ML = 250    # default glass/cup size
DEFAULT_DAILY_GOAL_ML = 2000 # recommended default daily water goal


# ---------------------- Helper / Validation Functions ----------------------

def prompt_float(prompt_text):
    """Prompt the user for a numeric value; returns None if invalid (not a number)."""
    raw = input(prompt_text).strip()
    try:
        return float(raw)
    except ValueError:
        return None


def prompt_menu_choice():
    """Prompt for a menu choice (1-5); returns the raw string entered."""
    return input("Enter your choice (1-5): ").strip()


# ---------------------- Display Functions ----------------------

def display_main_menu():
    print("\n" + "=" * 39)
    print("WATER INTAKE TRACKER")
    print("=" * 39)
    print("1. Log Water Intake")
    print("2. View Today's Progress")
    print("3. Set Daily Goal")
    print("4. View Intake History")
    print("5. Exit")
    print("=" * 39)


def log_water_intake(total_intake, intake_log):
    print("\n--- LOG WATER INTAKE ---")
    amount_ml = prompt_float("Enter amount of water consumed (ml): ")

    if amount_ml is None:
        print("Error: Invalid input. Numbers only, please try again.")
        return total_intake

    if amount_ml <= MIN_INTAKE_ML:
        print("Error: Amount must be a positive number greater than 0.")
        return total_intake

    if amount_ml > MAX_SINGLE_ENTRY_ML:
        print(f"Error: A single entry cannot exceed {MAX_SINGLE_ENTRY_ML} ml.")
        return total_intake

    total_intake += amount_ml
    timestamp = datetime.now().strftime("%I:%M %p")
    intake_log.append((timestamp, amount_ml))
    print("Water intake logged successfully!")
    return total_intake


def view_today_progress(total_intake, daily_goal):
    print("\n--- TODAY'S PROGRESS ---")
    remaining = daily_goal - total_intake
    percent_complete = (total_intake / daily_goal) * 100 if daily_goal > 0 else 0
    is_goal_met = total_intake >= daily_goal

    if is_goal_met:
        status = "Goal Met! Great job staying hydrated."
    elif percent_complete >= 50:
        status = "On Track. Keep going, you're doing great."
    else:
        status = "Behind Schedule. Drink up!"

    print(f"Daily Goal   : {daily_goal:.0f} ml")
    print(f"Total Intake : {total_intake:.0f} ml")
    print(f"Remaining    : {max(remaining, 0):.0f} ml")
    print(f"Progress     : {percent_complete:.1f}% completed")
    print(f"Status       : {status}")


def set_daily_goal(daily_goal):
    print("\n--- SET DAILY GOAL ---")
    new_goal = prompt_float("Enter your new daily water goal (ml): ")

    if new_goal is None:
        print("Error: Invalid input. Numbers only, please try again.")
        return daily_goal

    if new_goal <= 0:
        print("Error: Goal must be positive.")
        return daily_goal

    print(f"Daily goal updated to {new_goal:.0f} ml.")
    return new_goal


def view_intake_history(intake_log):
    print("\n--- INTAKE HISTORY ---")
    if not intake_log:
        print("No entries logged yet.")
        return

    for index, (timestamp, amount_ml) in enumerate(intake_log, start=1):
        print(f"{index}. {timestamp} - {amount_ml:.0f} ml")
    print(f"Total logged entries: {len(intake_log)}")


# ---------------------- Main Program Loop ----------------------

def main():
    total_intake = 0.0
    daily_goal = float(DEFAULT_DAILY_GOAL_ML)
    intake_log = []  # list of (timestamp, amount_ml) tuples

    print("Welcome to the Water Intake Tracker!")

    while True:
        display_main_menu()
        choice = prompt_menu_choice()

        if choice == "1":
            total_intake = log_water_intake(total_intake, intake_log)
        elif choice == "2":
            view_today_progress(total_intake, daily_goal)
        elif choice == "3":
            daily_goal = set_daily_goal(daily_goal)
        elif choice == "4":
            view_intake_history(intake_log)
        elif choice == "5":
            print("\nGoodbye! Stay hydrated!")
            break
        else:
            print("Error: Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
