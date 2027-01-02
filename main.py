"""Track daily coding activity and display progress toward a daily goal."""

DAILY_GOAL = 120


def calculate_total_time(sessions: list[int]) -> int:
    """Return the total duration of coding sessions in minutes."""
    return sum(sessions)


def calculate_daily_time(activity: dict[str, list[int]]) -> int:
    """Calculate the total daily coding time in minutes across all languages."""
    total_time = 0
    for sessions in activity.values():
        total_time += calculate_total_time(sessions)
    return total_time


def convert_minutes(total_time: int) -> tuple[int, int]:
    """Convert total minutes into hours and remaining minutes."""
    hours = total_time // 60
    minutes = total_time % 60
    return hours, minutes


def get_top_language(activity: dict[str, list[int]]) -> tuple[str, int]:
    """Return the language with the most coding time and its duration in minutes.

    Return ("No activity", 0) if there is no recorded coding time.
    If multiple languages have the same maximum time, return the first one.
    """
    best_language = None
    best_time = None

    for language, sessions in activity.items():
        total_time = calculate_total_time(sessions)
        if best_time is None or total_time > best_time:
            best_language = language
            best_time = total_time
    if best_language is None or best_time is None or best_time == 0:
        return "No activity", 0
    return best_language, best_time


def calculate_percentage(coding_time: int, total_time: int) -> float:
    """Calculate coding time as a percentage of the total time.

    Return 0.0 if the total time is zero or negative.
    """
    if total_time <= 0:
        return 0.0
    return coding_time / total_time * 100


def calculate_goal_progress(daily_time: int, daily_goal: int = DAILY_GOAL) -> float:
    """Calculate daily goal completion as a percentage.

    Both time values are measured in minutes.
    Progress may exceed 100 percent.
    """
    return calculate_percentage(daily_time, daily_goal)


def get_goal_status(goal_progress: float) -> str:
    """Return a status message based on the daily goal completion percentage."""
    if goal_progress <= 0:
        return "Not started"
    if goal_progress < 50:
        return "Keep going"
    if goal_progress < 100:
        return "Almost there"
    return "Goal completed!"


def generate_progress_bar(goal_progress: float, length: int = 20) -> str:
    """Generate a text-based progress bar of the specified length.

    Limit the displayed progress to a range of 0 to 100 percent.
    The default bar length is 20 characters.
    """
    goal_progress = min(goal_progress, 100)
    goal_progress = max(goal_progress, 0)
    filled_count = int(length * goal_progress / 100)
    filled = "█" * filled_count
    empty = "░" * (length - filled_count)
    progress_bar = filled + empty
    return progress_bar


def run_menu() -> None:
    """Display the main menu and handle user input."""
    while True:
        print(
            "\n==================================\n"
            f"{'DevTracker':^34}\n"
            "==================================\n"
        )
        print(
            "\n1. View statistics\n"
            "2. Add coding session\n"
            "3. Manage languages\n"
            "4. Change daily goal\n"
            "5. Reset daily statistics\n"
            "0. Exit\n\n"
        )
        choice = input("Select an option: ")

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("Invalid value. Check your input.")
            continue

        if choice == "0":
            print("Thank you for using DevTracker!")
            break


def main() -> None:
    """Display coding statistics and daily goal progress."""
    coding_activity: dict[str, list[int]] = {
        "Python": [25, 40, 15, 30],
        "SQL": [15, 20],
        "Bash": [20, 10, 17],
        "JavaScript": [12, 8],
    }
    print("\n---------- DevTracker ----------\n")

    daily_time = calculate_daily_time(coding_activity)
    daily_goal_progress = calculate_goal_progress(daily_time)
    daily_goal_status = get_goal_status(daily_goal_progress)
    goal_hours, goal_minutes = convert_minutes(DAILY_GOAL)
    progress_bar = generate_progress_bar(daily_goal_progress)

    for language, sessions in coding_activity.items():
        total_time = calculate_total_time(sessions)
        hours, minutes = convert_minutes(total_time)
        percent_time = calculate_percentage(total_time, daily_time)
        print(f"{language:<10} -> {hours}h {minutes}m ({percent_time:.2f}%)")

    daily_hours, daily_minutes = convert_minutes(daily_time)
    print(f"\nTotal coding time {daily_hours}h {daily_minutes}m")

    best_language, best_time = get_top_language(coding_activity)
    top_hours, top_minutes = convert_minutes(best_time)
    print(f"Top language -> {best_language} ({top_hours}h {top_minutes}m)")

    print("\n---------- DAILY GOAL ----------\n")
    print(
        f"{'Target':<15} {goal_hours}h {goal_minutes}m\n"
        f"{'Current':<15} {daily_hours}h {daily_minutes}m\n"
        f"{'Progress':<15} {daily_goal_progress:.2f}%\n"
        f"{'Status':<15} {daily_goal_status}\n"
        f"\n[{progress_bar}]\n"
        "\n--------------------------------"
    )


if __name__ == "__main__":
    main()
    run_menu()
