import random

subjects = [
    "Virat",
    "Shah Rukh",
    "Robin",
    "Sagar"
]

actions = [
    "launches",
    "cancels",
    "finds",
    "flies to"
]

places_or_things = [
    "Red Fort",
    "a hotel",
    "Mumbai",
    "Delhi"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place}!"

    print("\n" + headline)

    # strip() removes extra spaces
    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()

    if user_input == "no":
        print("\nThanks for using the Fake News Headline Generator. Have fun!")
        break