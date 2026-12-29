password = input()

length = len(password)
has_upper = any(ch.isupper() for ch in password)
has_lower = any(ch.islower() for ch in password)
has_digit = any(ch.isdigit() for ch in password)

print("Length:", length)
print("Reversed:", password[::-1])

if length >= 8 and has_upper and has_lower and has_digit:
    print("Strong")
else:
    print("Weak")
