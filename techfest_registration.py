print("Welcome to SMIT TechFest!")
print("Event organized by <Your Name Here> of APPDAET <Your Section>")

# Task 1: Registration Setup
try:
    num_participants = int(input("How many participants will register? "))
except ValueError:
    print("Invalid input. Please enter a number.")
    exit()

if num_participants <= 0:
    print("Invalid number of participants.")
    exit()

# Task 2: Collect Participant Information
participants = []

for i in range(num_participants):
    name = input("Enter participant name: ").strip()
    track = input("Enter chosen track: ").strip()
    participants.append({"name": name, "track": track})

print("\nRegistered Participants:\n")
for p in participants:
    print(f"{p['name']} - {p['track']}")

# Task 3: Track Diversity Report
tracks = {p['track'] for p in participants}

if len(tracks) < 2:
    print("\nNot enough variety in tracks.")
else:
    print("\nTracks offered in this event:")
    print(", ".join(tracks))

# Task 4: Duplicate Name Detection
seen_names = set()
duplicates = set()

for p in participants:
    name = p["name"]
    if name in seen_names:
        duplicates.add(name)
    else:
        seen_names.add(name)

if duplicates:
    for name in duplicates:
        print(f"Duplicate name found: {name}")
else:
    print("No duplicate names.")

# Task 5: Track Summary Report
track_summary = {}

for p in participants:
    track = p["track"]
    if track in track_summary:
        track_summary[track] += 1
    else:
        track_summary[track] = 1

print("\nParticipants per track:")
for track, count in track_summary.items():
    print(f"{track}: {count}")