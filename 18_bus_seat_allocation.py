n = int(input())
available_seats = 40

for _ in range(n):
    request = int(input())
    if request <= available_seats:
        available_seats -= request
        print("CONFIRMED")
    else:
        print("WAITLISTED")
