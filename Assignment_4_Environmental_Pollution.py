# Programming Assignment 4: Environmental Pollution Monitoring and Analysis
# Module 4 - Environmental Pollution

import matplotlib.pyplot as plt

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a valid numeric value.")

aqi = get_float("Enter Air Quality Index (AQI): ")
ph = get_float("Enter water pH: ")
turbidity = get_float("Enter turbidity (NTU): ")
dissolved_oxygen = get_float("Enter dissolved oxygen (mg/L): ")
noise = get_float("Enter noise level (dB): ")
noise_limit = get_float("Enter permissible noise limit (dB): ")

if aqi <= 50:
    aqi_category = "Good"
elif aqi <= 100:
    aqi_category = "Satisfactory"
elif aqi <= 200:
    aqi_category = "Moderate"
elif aqi <= 300:
    aqi_category = "Poor"
elif aqi <= 400:
    aqi_category = "Very Poor"
else:
    aqi_category = "Severe"

ph_status = "Within normal range" if 6.5 <= ph <= 8.5 else "Outside normal range"
noise_status = "Within limit" if noise <= noise_limit else "Above permissible limit"

print("\\nENVIRONMENTAL POLLUTION REPORT")
print(f"AQI: {aqi:.1f} - {aqi_category}")
print(f"Water pH: {ph:.2f} - {ph_status}")
print(f"Turbidity: {turbidity:.2f} NTU")
print(f"Dissolved oxygen: {dissolved_oxygen:.2f} mg/L")
print(f"Noise: {noise:.1f} dB - {noise_status}")

# A simple screening indicator; measurements use different units and are not directly equivalent.
flags = {
    "Air (AQI)": aqi > 100,
    "Water pH": not (6.5 <= ph <= 8.5),
    "Noise": noise > noise_limit,
    "Water turbidity": turbidity > 5,
    "Dissolved oxygen": dissolved_oxygen < 5,
}
issues = [name for name, flagged in flags.items() if flagged]
print("\\nParameters requiring attention:", ", ".join(issues) if issues else "No screening flags")
print("Note: The 'most polluted' parameter cannot be ranked scientifically across unlike units.")
print("\\nPREVENTION MEASURES")
print("- Use cleaner fuels, public transport and emission-control equipment.")
print("- Treat sewage and industrial wastewater before discharge.")
print("- Reduce plastic waste and control soil erosion to limit turbidity.")
print("- Maintain green belts and enforce appropriate noise limits.")
print("- Repeat measurements and compare them with applicable local standards.")

labels = ["AQI", "Turbidity (NTU)", "Noise (dB)"]
values = [aqi, turbidity, noise]
plt.figure(figsize=(8, 5))
plt.bar(labels, values)
plt.title("Recorded Environmental Parameters (raw values)")
plt.ylabel("Recorded value (different units)")
plt.tight_layout()
plt.savefig("assignment4_pollution_graph.png")
plt.show()
