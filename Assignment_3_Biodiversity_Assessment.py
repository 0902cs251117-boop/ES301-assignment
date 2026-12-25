# Programming Assignment 3: Biodiversity Assessment and Conservation Analysis
# Module 3 - Biodiversity and Its Conservation

import matplotlib.pyplot as plt

# Example dataset; edit or extend these records for a local ecosystem.
species = [
    {"name": "Neem", "group": "Plant", "population": 45, "category": "Common"},
    {"name": "Peepal", "group": "Plant", "population": 18, "category": "Common"},
    {"name": "Bengal Tiger", "group": "Animal", "population": 3, "category": "Endangered"},
    {"name": "Indian Vulture", "group": "Animal", "population": 2, "category": "Endangered"},
    {"name": "Sal Tree", "group": "Plant", "population": 12, "category": "Endemic"},
    {"name": "Indian Giant Squirrel", "group": "Animal", "population": 5, "category": "Endemic"},
]

total_population = sum(item["population"] for item in species)
total_species = len(species)
endangered_count = sum(1 for item in species if item["category"].lower() == "endangered")
endangered_percent = endangered_count / total_species * 100 if total_species else 0
minimum_population = min(item["population"] for item in species)
lowest = [item for item in species if item["population"] == minimum_population]

print("BIODIVERSITY ASSESSMENT REPORT")
print(f"{'Species':<26}{'Group':<12}{'Population':>12}{'Category':>16}")
for item in species:
    print(f"{item['name']:<26}{item['group']:<12}{item['population']:>12}{item['category']:>16}")
print(f"\\nTotal species: {total_species}")
print(f"Total population: {total_population}")
print(f"Endangered species: {endangered_count} ({endangered_percent:.2f}%)")
print("Lowest population species:", ", ".join(x["name"] for x in lowest))

print("\\nCONSERVATION SUGGESTIONS")
if endangered_count:
    print("- Protect and restore natural habitats of endangered species.")
    print("- Prevent hunting, poaching and illegal wildlife trade.")
    print("- Monitor endangered populations regularly.")
if any(x["category"].lower() == "endemic" for x in species):
    print("- Protect local habitats that support endemic species.")
print("- Promote native tree plantation and community awareness.")

names = [x["name"] for x in species]
counts = [x["population"] for x in species]
plt.figure(figsize=(10, 5))
plt.bar(names, counts)
plt.title("Population of Recorded Species")
plt.xlabel("Species")
plt.ylabel("Number of individuals")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig("assignment3_biodiversity.png")
plt.show()
