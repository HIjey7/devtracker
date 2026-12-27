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
