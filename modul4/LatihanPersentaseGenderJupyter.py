# %%
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# %%
current_dir = Path.cwd()

if (current_dir / "tips.csv").exists():
    file_csv = current_dir / "tips.csv"
else:
    file_csv = current_dir.parent / "tips.csv"

print("Lokasi file CSV:", file_csv)

# %%
data = pd.read_csv(file_csv)

# %%
gender_count = data["sex"].value_counts()
gender_percent = data["sex"].value_counts(normalize=True) * 100

hasil = pd.DataFrame({
    "Jumlah": gender_count,
    "Persentase (%)": gender_percent.round(2)
})

display(hasil)

# %%
plt.figure(figsize=(6, 6))
plt.pie(
    gender_count,
    labels=gender_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Persentase Laki-laki dan Perempuan yang Memberikan Tips")
plt.show()