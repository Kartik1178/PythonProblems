amount = int(input())

if amount >= 5000:
    final = amount * 0.80
elif amount >= 3000:
    final = amount * 0.90
elif amount >= 1000:
    final = amount * 0.95
else:
    final = amount

print(int(final))
