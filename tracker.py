"""
Run this file to start tracking your New Year's resolutions!
"""

import time
import json

tracker_data = {
    "resolutions": {}
}

def await_input() -> str:
    return input("> ")

def clear_terminal() -> None:
    print("\x1b[2J\x1b[H", end="")

def option_menu(options: list[str]) -> None:
    for index, option in enumerate(options):
        print(f"{index + 1}. {option}")


def tracker_menu() -> None:
    while True:
        clear_terminal()
        option_menu([
            "Check in",
            "Add new resolution",
            "Edit resolution",
            "Exit"
        ])
        select = await_input()
        match select:
            case "1":
                pass
            case "2":
                pass
            case "3":
                pass
            case "4":
                break
    

def load_tracker() -> None:
    clear_terminal()
    filename = input("Enter the name of the file to open: ")
    if not filename.endswith(".json"):
        filename = filename + ".json"
    try:
        with open(filename, "r", encoding="utf-8") as f:
            tracker_data = json.load(f)
        tracker_menu()
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(tracker_data, f, indent=4)
    except FileNotFoundError:
        print("Error: No file with that name exists")

def new_tracker() -> None:
    clear_terminal()
    filename = input("Name your new file: ")
    if not filename:
        print("Error: Provide a file name")
        return
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(tracker_data, f, indent=4)
    tracker_menu()
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(tracker_data, f, indent=4)

clear_terminal()
print("Welcome to Egg Pixelated's Resolution Tracker!")
option_menu(["Load a tracker", "Create a new tracker"])
select = await_input()
match select:
    case "1":
        load_tracker()
    case "2":
        new_tracker()
