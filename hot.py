import random

print("Who are you?")
user_name = input("> ")
print(f"Hello, {user_name}!")

print("Tossing a coin...")

results = []
for i in range(1, 4):
    res = random.choice(["Heads", "Tails"])
    results.append(res)
    print(f"Round {i}: {res}")

heads_count = results.count("Heads")
tails_count = results.count("Tails")

print(f"Heads: {heads_count}, Tails: {tails_count}")

if heads_count > tails_count:
    print(f"{user_name} won!")
else:
    print(f"{user_name} lost!")