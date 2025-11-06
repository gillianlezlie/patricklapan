print("Welcome to SMIT TechFest!")
print("Event organized by <Your Name Here> of APPDAET <Your Section>")


try:
    num_participants = int(input("How many participants will register? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if num_participants <= 0:
    print("Invalid number of participants.")
    exit()

try:
    num_participants = int(input("How many participants will register? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if num_participants <= 0:
    print("Invalid number of participants.")
    exit()

tracks = {p['track'] for p in participants}

if len(tracks) < 2:
    print("\nNot enough variety in tracks.")
else:
    print("\nTracks offered in this event:")
    print(", ".join(tracks))