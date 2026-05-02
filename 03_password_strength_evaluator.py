password = input()

has_digit = False
has_upper = False
length_valid = len(password) >= 8

for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True

if has_digit and has_upper and length_valid:
    print("STRONG")
else:
    print("WEAK")
