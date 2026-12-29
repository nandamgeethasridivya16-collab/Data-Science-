n = int(input())
days = [set(input().split()) for _ in range(n)]

every_day = set.intersection(*days)

count = {}
for day in days:
    for name in day:
        count[name] = count.get(name, 0) + 1

only_one = [name for name in count if count[name] == 1]

sizes = [len(day) for day in days]
most = max(sizes)
best = sizes.index(most) + 1

print("Every day:", " ".join(sorted(every_day)) or "None")
print("Only one day:", " ".join(sorted(only_one)) or "None")
print(f"Best day: {best} ({most} students)")
