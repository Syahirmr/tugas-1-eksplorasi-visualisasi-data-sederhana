import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load dataset iris dalam bentuk DataFrame
iris = load_iris(as_frame=True)
data = iris.frame.copy()

# Ubah target angka jadi nama species
data["species"] = data["target"].map(dict(enumerate(iris.target_names)))

# Tampilkan 10 data awal
print("10 data teratas:")
print(data.head(10))

# Ringkasan rata-rata fitur petal per species
rata_petal = data.groupby("species")[["petal length (cm)", "petal width (cm)"]].mean().round(2)
print("\nRata-rata petal per species:")
print(rata_petal)

# Visualisasi 1: Scatter plot petal length vs petal width
plt.figure(figsize=(8, 6))

for species in data["species"].unique():
    subset = data[data["species"] == species]
    plt.scatter(
        subset["petal length (cm)"],
        subset["petal width (cm)"],
        label=species
    )

plt.title("Sebaran Petal Length vs Petal Width pada Dataset Iris")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.legend()
plt.show()

# Visualisasi 2: Bar chart rata-rata petal length per species
mean_petal_length = data.groupby("species")["petal length (cm)"].mean()

plt.figure(figsize=(8, 5))
plt.bar(mean_petal_length.index, mean_petal_length.values)
plt.title("Rata-rata Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Rata-rata Petal Length (cm)")
plt.show()