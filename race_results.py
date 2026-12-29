n = int(input())

runners = []
for _ in range(n):
    name, time = input().split()
    runners.append((name, int(time)))

runners.sort(key=lambda r: (r[1], r[0]))

for position, (name, time) in enumerate(runners, start=1):
    print(f"{position}. {name} - {time}")
