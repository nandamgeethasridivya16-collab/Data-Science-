n = int(input())
for i in range(n):
    data = input().split()
    name = data[0]
    with open(name, 'w') as f:
        for value in data[1:]:
            f.write(value + '\n')
q = int(input())
for i in range(q):
    name = input()
    try:
        with open(name, 'r') as f:
            total = sum(int(line) for line in f)
        print(f'{name}: {total}')
    except FileNotFoundError:
        print(f'{name}: File not found')
    except ValueError:
        print(f'{name}: Bad data')
