import random

dice_faces = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅"
}

print("🎲 Dice Rolling Simulator 🎲")

while True:
    input("Press Enter to roll the dice...")

    roll = random.randint(1, 6)

    print("You rolled:", roll)
    print(dice_faces[roll])

    again = input("Roll again? (yes/no): ")

    if again.lower() != "yes":
        print("Game Over!")
        break