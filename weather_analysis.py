import pandas as pd
import matplotlib.pyplot as plt

# Load weather dataset
data = pd.read_csv("weather_data.csv")

# Display weather data
print("WEATHER DATA ANALYSIS")
print(data)

# Display basic information
print("\nDataset Information:")
print(data.info())

# Calculate average temperature
average = data["Temperature"].mean()

print("\nAverage Temperature:", average, "°C")


# Calculate weather statistics
print("\n--- WEATHER STATISTICS ---")

print("Maximum Temperature:", data["Temperature"].max(), "°C")

print("Minimum Temperature:", data["Temperature"].min(), "°C")

print("Average Humidity:", data["Humidity"].mean(), "%")

print("Total Rainfall:", data["Rainfall"].sum(), "mm")

# Temperature visualization
plt.figure(figsize=(10, 5))

plt.plot(data["Date"], data["Temperature"], marker="o")

plt.title("Chennai Temperature Analysis")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()

# Rainfall visualization
plt.figure(figsize=(10, 5))

plt.bar(data["Date"], data["Rainfall"])

plt.title("Chennai Rainfall Analysis")
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Humidity visualization
plt.figure(figsize=(10, 5))

plt.bar(data["Date"], data["Humidity"])

plt.title("Chennai Humidity Analysis")
plt.xlabel("Date")
plt.ylabel("Humidity (%)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()