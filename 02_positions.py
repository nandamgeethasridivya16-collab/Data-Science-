numbers = list(map(int, input().split()))
q = int(input())
for i in range(q):
    position = input()
    try:
        print(numbers[int(position)])
    except ValueError:
        print('Invalid position')
    except IndexError:
        print('Position out of range')
    finally:
        print('Checked')
