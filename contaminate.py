import csv
import random

def contaminate_training(benign, attacks, percent, seed=7):
    random.seed(seed)

    total = len(benign)
    attack_count = round(total * percent / 100)

    if attack_count > len(attacks):
        raise ValueError("Not enough attack samples")

    contaminated = benign.copy()
    positions = random.sample(range(total), attack_count)
    selected_attacks = random.sample(attacks, attack_count)

    for position, attack in zip(positions, selected_attacks):
        contaminated[position] = attack

    actual_percent = 100 * attack_count / total

    print(f"Contamination: {actual_percent:.1f}%")
    print(f"Malicious samples inserted: {attack_count}")
    print(f"Total training samples: {total}")

    return contaminated


# Synthetic data to test the pipeline
benign = [[i, 0] for i in range(100)]
attacks = [[i, 1] for i in range(20)]

train_5 = contaminate_training(benign, attacks, 5)
train_10 = contaminate_training(benign, attacks, 10)

assert sum(row[1] for row in train_5) == 5
assert sum(row[1] for row in train_10) == 10

print("Sanity checks passed!")