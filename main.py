coding_activity: dict[str, list[int]] = {
    "Python": [25, 40, 15, 30],
    "SQL": [15, 20],
    "Bash": [35, 54, 77],
    "JavaScript": [12, 8],
}


def calculate_total_time(sessions: list[int]) -> int:
    return sum(sessions)


def calculate_daily_time(activity: dict[str, list[int]]) -> int:
    total_time = 0
    for sessions in activity.values():
        total_time += calculate_total_time(sessions)
    return total_time


def convert_minutes(total_time: int) -> tuple[int, int]:
    hours = total_time // 60
    minutes = total_time % 60

    return hours, minutes


def get_top_language(activity: dict[str, list[int]]) -> tuple[str, int]:
    best_language = None
    best_time = None

    for language, sessions in activity.items():
        total_time = calculate_total_time(sessions)
        if best_time is None or total_time > best_time:
            best_language = language
            best_time = total_time
    if best_language is None or best_time is None or best_time == 0:
        return "No activity", 0
    else:
        return best_language, best_time


for language, sessions in coding_activity.items():
    total_time = calculate_total_time(sessions)
    hours, minutes = convert_minutes(total_time)
    print(f"{language} -> {hours}h {minutes}m")


daily_time = calculate_daily_time(coding_activity)
daily_hours, daily_minutes = convert_minutes(daily_time)
print(f"\nTotal coding time {daily_hours}h {daily_minutes}m")


best_language, best_time = get_top_language(coding_activity)
top_hours, top_minutes = convert_minutes(best_time)
print(f"Top language -> {best_language} ({top_hours}h {top_minutes}m)")
