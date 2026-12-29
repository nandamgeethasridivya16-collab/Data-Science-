class InvalidMarksError(Exception):
    pass


n = int(input())
with open('marks.txt', 'w') as f:
    for i in range(n):
        f.write(input() + '\n')
with open('marks.txt', 'r') as f:
    with open('valid.txt', 'w') as v:
        for i, line in enumerate(f, 1):
            try:
                marks = int(line.split()[1])
                if marks < 0 or marks > 100:
                    raise InvalidMarksError
                v.write(line)
            except IndexError:
                print(f'Line {i}: Marks missing')
            except ValueError:
                print(f'Line {i}: Not a number')
            except InvalidMarksError:
                print(f'Line {i}: Out of range')
count = 0
total = 0
with open('valid.txt', 'r') as f:
    for line in f:
        count += 1
        total += int(line.split()[1])
print('Valid lines:', count)
try:
    print(f'Average: {total / count:.2f}')
except ZeroDivisionError:
    print('Average: Not available')
filename = input()
try:
    with open(filename, 'r') as f:
        print('File found')
except FileNotFoundError:
    print('File not found')
