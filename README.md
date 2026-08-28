Water Intake Tracker

A console-based hydration monitoring application written in Python 3. Set a daily water goal, log your intake throughout the day, and instantly see your progress — no database, no setup, just run and go.

Features:
- Log Water Intake — record each glass or bottle of water you drink, with a timestamp
- View Today's Progress — see total intake, remaining amount, percent of goal completed, and a hydration status message (Goal Met / On Track / Behind Schedule)
- Set Daily Goal — personalize your daily water target in milliliters
- View Intake History — review every entry logged during the session
- Input Validation — clear error messages for invalid, negative, or out-of-range input

Requirements
- Python 3.6 or later (no external libraries needed)

Notes / Limitations
- Data is stored only for the current session (in memory) and is not saved after the program closes
- Tracks a single user per session — no multi-user profiles
- No database or cloud connection
- No real push notifications or reminders — this is a console application only
- Timestamps follow the local system clock of the machine running the script (no timezone conversion)

license
Feel free to use, modify, and distribute this project for personal or educational purposes.
