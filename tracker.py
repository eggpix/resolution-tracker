"""
Run this file to start tracking your New Year's resolutions!
"""

import time
import json

tracker_data = {
    "resolutions": {}
}

check_in_goal = {
    0: "None",
    1: "Daily",
    2: "Weekly",
    3: "Monthly"
}

def await_input() -> str:
    return input("> ")

def clear_terminal() -> None:
    print("\x1b[2J\x1b[H", end="")

def option_menu(options: list[str]) -> None:
    for index, option in enumerate(options):
        print(f"{index + 1}. {option}")

def get_goal_frequency() -> int:
    """Prompt user for frequency of check-in goals"""
    print("How often do you want to check in?")
    print("Forgetting to check in will cause your streak to reset")
    option_menu(["Daily", "Weekly", "Monthly" "Don't set a check-in goal"])
    select = await_input()
    goal_frequency = 0
    match select:
        case "1":
            goal_frequency = 1 # Daily
        case "2":
            goal_frequency = 2 # Weekly
        case "3":
            goal_frequency = 3 # Monthly
        case "4":
            goal_frequency = 0 # None
        case _:
            print("Selected option 4: None")
            await_input()
    return goal_frequency

def prompt_new_resolution() -> dict:
    """Prompt user for new resolution creation"""
    print("Create a new resolution\n")
    print("Enter a name for your resolution")
    resolution_name = await_input()
    print("Enter a short description of your resolution")
    resolution_description = await_input()
    goal_frequency = get_goal_frequency()
    return {
        "name": resolution_name,
        "desc": resolution_description,
        "freq": goal_frequency
    }

def prompt_edit_resolution(resolution: dict) -> dict:
    """Prompt the user to edit an existing resolution"""
    global tracker_data
    print("What would you like to change?")
    option_menu([
        f"Name ({resolution["name"]})",
        f"Description ({resolution["desc"][:15].strip()}...)",
        f"Check-In Goal (Currently: {check_in_goal[resolution["freq"]]})"])
    select = await_input()
    match select:
        case "1":
            print("Enter a new name")
            new_name = await_input()
            tracker_data["resolutions"][new_name] = tracker_data["resolutions"].pop(resolution["name"])
            tracker_data["resolutions"][new_name]["name"] = new_name
        case "2":
            print("Enter a new description")
            new_description = await_input
            resolution["desc"] = new_description
        case "3":
            new_goal_frequency = get_goal_frequency()
            resolution["freq"] = new_goal_frequency

def tracker_menu() -> None:
    global tracker_data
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
                # Check in
                pass
            case "2":
                # Add new resolution
                clear_terminal()
                resolution_data = prompt_new_resolution()
                tracker_data["resolutions"][resolution_data["name"]] = resolution_data

                clear_terminal()
                print(f"Created new resolution: {resolution_data["name"]}")
                await_input()
            case "3":
                # Edit resolution
                clear_terminal()
                print("Which resolution would you like to edit?")
                namelist = []
                for resolution in tracker_data["resolutions"].values():
                    namelist.append(resolution["name"])
                option_menu(namelist)
                select = await_input()
                resolution = {}
                try:
                    resolution = tracker_data["resolutions"][namelist[int(select) - 1]]
                except:
                    print("Invalid entry")
                    await_input()
                    continue
                clear_terminal()
                new_resolution_data = prompt_edit_resolution(resolution)
            case "4":
                # Exit
                break
    
def load_tracker() -> None:
    global tracker_data
    clear_terminal()
    print("Enter the name of the file to open")
    filename = await_input()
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
    print("Name your new file")
    filename = await_input()
    if not filename:
        print("Error: Provide a file name")
        return
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(tracker_data, f, indent=4)
    tracker_menu()
    with open(f"{filename}.json", "w", encoding="utf-8") as f:
        json.dump(tracker_data, f, indent=4)

# File entry
clear_terminal()
print("Welcome to Egg Pixelated's Resolution Tracker!")
option_menu(["Load a tracker", "Create a new tracker"])
select = await_input()
match select:
    case "1":
        load_tracker()
    case "2":
        new_tracker()
