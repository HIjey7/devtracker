coding_activity: dict[str, list[int]] = {
    "Python": [25, 40, 15, 30],
    "SQL": [15, 20],
    "Bash": [10, 5],
    "JavaScript": [12, 8]
}


def calculate_total_time(sessions: list[int]) -> int:
    return sum(sessions)


for language, sessions in coding_activity.items():
    result = calculate_total_time(sessions)
    print(f"{language} -> {result} min")


def calculate_daily_time(activity: dict[str, list[int]]) -> int:
    total_time = 0
    for sessions in activity.values():
        total_time += calculate_total_time(sessions)
    return total_time

daily_time = calculate_daily_time(coding_activity)
print(f"\nTotal coding time {daily_time} min")

