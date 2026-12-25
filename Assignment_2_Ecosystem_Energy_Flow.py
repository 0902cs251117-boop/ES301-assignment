# Programming Assignment 2: Ecosystem Analysis - Food Chain and Energy Flow
# Module 2 - Ecosystems

import matplotlib.pyplot as plt

def calculate_flow(initial_energy):
    levels = ["Producers", "Primary consumers", "Secondary consumers", "Tertiary consumers"]
    available = [initial_energy]
    for _ in range(3):
        available.append(available[-1] * 0.10)
    rows = []
    for i, level in enumerate(levels):
        transferred = available[i + 1] if i < 3 else 0
        lost = available[i] - transferred
        rows.append((level, available[i], transferred, lost))
    return levels, available, rows

def get_positive(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter zero or a positive value.")
                continue
            return value
        except ValueError:
            print("Enter a valid number.")

print("ECOSYSTEM ENERGY FLOW (10% LAW)")
forest_energy = get_positive("Enter initial producer energy for forest (kJ): ")
grassland_energy = get_positive("Enter initial producer energy for grassland (kJ): ")

forest = calculate_flow(forest_energy)
grassland = calculate_flow(grassland_energy)

for name, result in [("FOREST", forest), ("GRASSLAND", grassland)]:
    print(f"\\n{name} ECOSYSTEM")
    print(f"{'Trophic level':<25}{'Available (kJ)':>17}{'Transferred (kJ)':>19}{'Lost (kJ)':>14}")
    for level, available, transferred, lost in result[2]:
        print(f"{level:<25}{available:>17.2f}{transferred:>19.2f}{lost:>14.2f}")

x = range(4)
plt.figure(figsize=(9, 5))
plt.plot(x, forest[1], marker="o", label="Forest")
plt.plot(x, grassland[1], marker="s", label="Grassland")
plt.xticks(list(x), forest[0], rotation=12)
plt.ylabel("Energy available (kJ)")
plt.title("Energy Available at Different Trophic Levels")
plt.legend()
plt.tight_layout()
plt.savefig("assignment2_energy_flow.png")
plt.show()
