n = int(input())
with open('notes.txt', 'w') as f:
    for i in range(n):
        f.write(input() + '\n')
with open('notes.txt', 'r') as f:
    lines = f.readlines()
print('Lines:', len(lines))
print('Words:', sum(len(line.split()) for line in lines))
print('Characters:', sum(len(line.rstrip('\n')) for line in lines))
