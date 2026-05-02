correct_pin = input()
attempts = [input(), input(), input()]

access_granted = False
for attempt in attempts:
    if attempt == correct_pin:
        print("ACCESS GRANTED")
        access_granted = True
        break

if not access_granted:
    print("LOCKED")
