n = int(input())

subjects = {}
totals = {}

for _ in range(n):
    name, subject, marks = input().split()
    marks = int(marks)

    if subject not in subjects:
        subjects[subject] = []
    subjects[subject].append((name, marks))

    totals[name] = totals.get(name, 0) + marks

for subject in sorted(subjects):
    records = subjects[subject]
    highest = max(marks for name, marks in records)
    toppers = sorted(name for name, marks in records if marks == highest)
    print(f"{subject}: {highest} - {' '.join(toppers)}")

topper = min(totals, key=lambda name: (-totals[name], name))
print(f"Overall topper: {topper} ({totals[topper]})")
