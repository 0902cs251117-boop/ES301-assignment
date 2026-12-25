# Programming Assignment 5: Rainwater Harvesting and Water Conservation Calculator
# Module 5 - Social Issues and the Environment

def get_float(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                print(f"Value must be at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Enter a valid number.")

area = get_float("Enter rooftop area (m^2): ")
rainfall = get_float("Enter annual rainfall (mm): ")
efficiency = get_float("Enter collection efficiency (0 to 1): ")
while efficiency > 1:
    print("Efficiency must be between 0 and 1.")
    efficiency = get_float("Enter collection efficiency (0 to 1): ")

people = get_float("Enter number of people: ")
daily_use = get_float("Enter daily water consumption per person (litres): ")

harvested_m3 = area * rainfall * efficiency / 1000
annual_demand_litres = people * daily_use * 365
annual_demand_m3 = annual_demand_litres / 1000
coverage = harvested_m3 / annual_demand_m3 * 100 if annual_demand_m3 else 0
coverage_limited = min(coverage, 100)

print("\\nRAINWATER HARVESTING AND WATER CONSERVATION REPORT")
print(f"Potential rainwater harvested: {harvested_m3:.2f} m^3 ({harvested_m3 * 1000:.0f} litres)")
print(f"Annual water demand: {annual_demand_m3:.2f} m^3 ({annual_demand_litres:.0f} litres)")
print(f"Water demand coverage: {coverage:.2f}%")
print(f"Maximum usable share of demand: {coverage_limited:.2f}%")
print("\\nWATER CONSERVATION MEASURES")
print("- Install rooftop gutters, filters and a properly sized storage tank.")
print("- Use first-flush arrangements and clean the system before monsoon.")
print("- Recharge groundwater through suitable, locally approved structures.")
print("- Repair leaks and use low-flow taps and water-efficient fixtures.")
print("- Reuse treated greywater for gardening and cleaning where appropriate.")
print("Note: Actual usable yield depends on roof material, rainfall distribution, storage and water quality.")
