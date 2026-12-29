<div align="center">

# ⚡ DevTracker

**Track your coding. Build your habits. Level up your skills.**

![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![In development](https://img.shields.io/badge/Status-In_Development-F59E0B?style=for-the-badge)
![Target v0.1.0](https://img.shields.io/badge/Target-v0.1.0-8B5CF6?style=for-the-badge)

[Preview](#preview) · [Quick start](#quick-start) · [Configuration](#configuration) · [Roadmap](#roadmap)

</div>

DevTracker is a Python command-line app that turns a day of coding sessions into a report. See how much time you spent on each language, which one you used most, and how close you came to your daily goal.

**The current version uses sample sessions in `main.py`.** You can replace them with your own times. Automatic tracking through WakaTime and export to Obsidian are planned.

## Preview

The sample sessions add up to 3 hours and 32 minutes. With a two-hour goal, the bar fills up and the percentage keeps counting.

```text
---------- DevTracker ----------

Python     -> 1h 50m (51.89%)
SQL        -> 0h 35m (16.51%)
Bash       -> 0h 47m (22.17%)
JavaScript -> 0h 20m (9.43%)

Total coding time 3h 32m
Top language -> Python (1h 50m)

---------- DAILY GOAL ----------

Target          2h 0m
Current         3h 32m
Progress        176.67%
Status          Goal completed!

[████████████████████]

--------------------------------
```

## Quick start

Download or clone the repository and open a terminal in the folder containing `main.py`. The project uses Python 3.14 and requires no third-party packages.

**Windows**

```powershell
py main.py
```

**macOS and Linux**

```bash
python3 main.py
```

The report prints to the terminal. You can run the demo without a WakaTime account or an API key.

## Configuration

Edit these two values in `main.py`, save the file, and run it again.

| Setting | Location | What to enter |
| --- | --- | --- |
| `DAILY_GOAL` | Top of the file | A positive number of minutes. The default is `120` (2 hours). |
| `coding_activity` | Inside `main()` | A dictionary of languages and session lengths in whole minutes. |

For example, to record two Python sessions and one SQL session, replace the sample dictionary inside `main()` with the following, keeping the indentation.

```python
    coding_activity: dict[str, list[int]] = {
        "Python": [25, 35],
        "SQL": [30],
    }
```

This gives you 90 minutes of coding time, or 75% of the default goal. Python accounts for 60 of those minutes.

## Report details

- **Language share** measures each language against the total time coded that day.
- **Top language** goes to the first language listed if two or more tie for the lead. When the total is zero, the report shows `No activity`.
- **Goal progress** measures total coding time against the daily goal. The 20-cell bar stops at 100%, while the percentage shows the full result.

| Daily progress | Status |
| --- | --- |
| 0% | Not started |
| Above 0% and below 50% | Keep going |
| 50% to below 100% | Almost there |
| 100% or more | Goal completed! |

## Roadmap

I started DevTracker to learn Python by building a tool I could use every day. The plan is to grow the CLI into a backend service, one working version at a time.

| Version | Milestone | Status |
| --- | --- | --- |
| **v0.1.0** | **Coding statistics and daily goals** | 🟡 Preparing release |
| v0.2.0 | Interactive CLI | Planned |
| v0.3.0 | Language levels, XP, streaks and achievements | Planned |
| v0.4.0 | Local storage and session history | Planned |
| v0.5.0 | WakaTime integration | Planned |
| v0.6.0 | Obsidian export | Planned |
| v0.7.0 | PostgreSQL and SQLAlchemy | Planned |
| v0.8.0 | REST API with FastAPI | Planned |
| v0.9.0 | Automated tests with pytest | Planned |
| v1.0.0 | Production release with Docker | Planned |

## Inspiration

[**Coding Progression System**](https://github.com/code-nikITa/coding-progression-system) by [@code-nikITa](https://github.com/code-nikITa) inspired the idea of turning daily coding time into visible progress.

---

<div align="center">

**Maxim Syurkov** · [@HIjey7](https://github.com/HIjey7)  
Started on December 27, 2026

*Consistency over perfection.*

</div>
