import random

rules = {
    ("rock", "scissors"): "win",
    ("scissors", "paper"): "win",
    ("paper", "rock"): "win"
}

player_points = 0
cpu_points = 0

while True:
    player = input("\nEnter rock / paper / scissors: ").strip().lower()
    if player not in ["rock", "paper", "scissors"]:
        print("Invalid input")
        continue

    cpu = random.choice(["rock", "paper", "scissors"])
    print("Computer chose:", cpu)

    if player == cpu:
        print("Result: Tie")
    elif (player, cpu) in rules:
        player_points += 1
        print("Result: You Win")
    else:
        cpu_points += 1
        print("Result: Computer Wins")

    print(f"Score  You: {player_points} | Computer: {cpu_points}")

    if input("Continue? (y/n): ").lower() != "y":
        print("Thanks for playing!")
        break