coding_activity: dict[str, list[int]] = {
    "Python": [25, 40, 15, 30],
    "SQL": [15, 20],
    "Bash": [10, 5],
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


for language, sessions in coding_activity.items():
    total_time = calculate_total_time(sessions)
    hours, minutes = convert_minutes(total_time)
    print(f"{language} -> {hours}h {minutes}m")


daily_time = calculate_daily_time(coding_activity)
hours, minutes = convert_minutes(daily_time)
print(f"\nTotal coding time {hours}h {minutes}m")
