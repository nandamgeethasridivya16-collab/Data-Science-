class InsufficientFundsError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError
    if amount > balance:
        raise InsufficientFundsError
    return balance - amount


balance = int(input())
n = int(input())
for i in range(n):
    amount = int(input())
    try:
        balance = withdraw(balance, amount)
        print('Balance:', balance)
    except ValueError:
        print('Invalid amount')
    except InsufficientFundsError:
        print('Insufficient funds')
print('Final balance:', balance)
