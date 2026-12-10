import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "..", "Dataset", "health_data.json")


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {"logs": []}


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def calculate_bmi():
    print("\n--- BMI Calculator ---")
    try:
        weight = float(input("Enter your weight (kg): "))
        height_cm = float(input("Enter your height (cm): "))
        height_m = height_cm / 100
        bmi = round(weight / (height_m ** 2), 2)

        if bmi < 18.5:
            status = "Underweight"
        elif 18.5 <= bmi < 24.9:
            status = "Normal weight"
        elif 25 <= bmi < 29.9:
            status = "Overweight"
        else:
            status = "Obese"

        print(f"Your BMI is: {bmi} ({status})")
    except ValueError:
        print("Invalid input! Please enter numeric values.")


def log_daily_health(data):
    print("\n--- Log Daily Health ---")
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        water_liters = float(input("Water intake today (liters): "))
        calories_in = int(input("Calories consumed (kcal): "))
        workout = input("Workout type (e.g., Running, Yoga, None): ")
        duration_mins = int(input("Workout duration (minutes): "))

        entry = {
            "date": date_str,
            "water_liters": water_liters,
            "calories_in": calories_in,
            "workout": workout,
            "duration_mins": duration_mins
        }

        data["logs"].append(entry)
        save_data(data)
        print("Entry saved successfully!")
    except ValueError:
        print("Invalid input! Please enter valid numbers for water, calories, and duration.")


def view_history(data):
    print("\n--- Health Log History ---")
    logs = data.get("logs", [])
    if not logs:
        print("No health records found yet.")
        return

    for idx, entry in enumerate(logs, start=1):
        print(
            f"{idx}. [{entry['date']}] "
            f"Water: {entry['water_liters']}L | "
            f"Calories: {entry['calories_in']} kcal | "
            f"Workout: {entry['workout']} ({entry['duration_mins']} mins)"
        )


def main():
    data = load_data()
    while True:
        print("\n==============================")
        print("   PERSONAL HEALTH TRACKER    ")
        print("==============================")
        print("1. Calculate BMI")
        print("2. Log Daily Health Metrics")
        print("3. View Health History")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            calculate_bmi()
        elif choice == "2":
            log_daily_health(data)
        elif choice == "3":
            view_history(data)
        elif choice == "4":
            print("Stay healthy! Exiting...")
            break
        else:
            print("Invalid choice. Please select 1 to 4.")


if __name__ == "__main__":
    main()
