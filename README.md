# Student Study & Attendance Tracker (Python)

A Python automation script that tracks daily study hours and task completion from a CSV log, calculates subject-wise totals and completion rate, generates a bar chart (`study_chart.png`), and automatically creates `study_alert.txt` when weekly target hours fall short.

## Tools & Concepts Used
- **Python:** `csv` module, dictionaries, percentage calculation, conditional alerts (`if/else`), automated file I/O, and `matplotlib`.

## Files Included
- `study_log.csv` — Sample study and task completion log.
- `study_analyzer.py` — Main analysis, alert generator, and chart script.
- `study_alert.txt` — Auto-generated alert when weekly study hours are below target.
- `study_chart.png` — Subject-wise study hours bar chart.

## How to Run
```bash
python study_analyzer.py
