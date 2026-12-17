import csv
import matplotlib.pyplot as plt

weekly_target = 10.0
subject_hours = {}
total_hours = 0.0
completed_tasks = 0
total_tasks = 0

with open("study_log.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        subject = row["Subject"].strip()
        hours = float(row["Hours"])
        completed = row["Completed"].strip().lower()

        total_hours += hours
        total_tasks += 1
        if completed == "yes":
            completed_tasks += 1

        subject_hours[subject] = subject_hours.get(subject, 0) + hours

completion_rate = (completed_tasks / total_tasks) * 100 if total_tasks else 0

print("=== Weekly Study & Attendance Summary ===")
for subject, hrs in subject_hours.items():
    print(f"{subject}: {hrs:.1f} hrs")

print(f"\nTotal Study Hours: {total_hours:.1f} / {weekly_target:.1f} hrs")
print(f"Task Completion Rate: {completed_tasks}/{total_tasks} ({completion_rate:.0f}%)")

if total_hours < weekly_target:
    shortfall = weekly_target - total_hours
    alert_msg = (
        f"STUDY ALERT!\n"
        f"Weekly Target: {weekly_target:.1f} hrs\n"
        f"Completed: {total_hours:.1f} hrs\n"
        f"Shortfall: {shortfall:.1f} hrs remaining.\n"
        f"Action: Add {shortfall:.1f} extra hours this weekend (focus on lowest-hour subjects).\n"
    )
    print(f"\nAlert: Target missed by {shortfall:.1f} hrs! Saved to study_alert.txt")
    with open("study_alert.txt", mode="w", encoding="utf-8") as alert_file:
        alert_file.write(alert_msg)
else:
    print("\nStatus: Weekly study target achieved! Great consistency.")

subjects = list(subject_hours.keys())
hours_list = list(subject_hours.values())

plt.figure(figsize=(8, 5))
plt.bar(subjects, hours_list)
plt.title("Study Hours by Subject")
plt.xlabel("Subject")
plt.ylabel("Hours")
plt.tight_layout()
plt.savefig("study_chart.png")
plt.close()

print("Saved chart to study_chart.png")