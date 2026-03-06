import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Ambil folder utama project
root_dir = Path(__file__).resolve().parent.parent
file_csv = root_dir / "tips.csv"

# Baca data
data = pd.read_csv(file_csv)

# Hitung jumlah dan persentase gender
gender_count = data["sex"].value_counts()
gender_percent = data["sex"].value_counts(normalize=True) * 100

# Tampilkan tabel hasil
hasil = pd.DataFrame({
    "Jumlah": gender_count,
    "Persentase (%)": gender_percent.round(2)
})

print("Data sebaran gender pemberi tips:")
print(hasil)

# Visualisasi pie chart
plt.figure(figsize=(6, 6))
plt.pie(
    gender_count,
    labels=gender_count.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Persentase Laki-laki dan Perempuan yang Memberikan Tips")
plt.show()