import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

FILE_NAME = "garis-kemiskinan-menurut-provinsi-di-indonesia-september-2021.csv"

root_dir = Path(__file__).resolve().parent.parent
file_csv = root_dir / FILE_NAME

if not file_csv.exists():
    raise FileNotFoundError(f"File {FILE_NAME} tidak ditemukan di folder utama project.")

data = pd.read_csv(file_csv, sep=";")
data.columns = [col.strip() for col in data.columns]

for col in ["Kota", "Desa", "Kota+Desa"]:
    data[col] = pd.to_numeric(data[col], errors="coerce")

data["Gap_Desa_Kota"] = data["Desa"] - data["Kota"]

print("10 data teratas:")
print(data.head(10))

print("\nRata-rata:")
print(data[["Kota", "Desa", "Kota+Desa"]].mean().round(2))

print("\nTop 5 Kota+Desa tertinggi:")
print(data.nlargest(5, "Kota+Desa")[["Provinsi", "Kota+Desa"]])

print("\nTop 5 Kota+Desa terendah:")
print(data.nsmallest(5, "Kota+Desa")[["Provinsi", "Kota+Desa"]])

# Visual 1
plot1 = data.sort_values("Kota+Desa", ascending=True).reset_index(drop=True)
y_pos = range(len(plot1))
bar_h = 0.4

plt.figure(figsize=(12, 14))
plt.barh([y - bar_h/2 for y in y_pos], plot1["Kota"], height=bar_h, label="Kota")
plt.barh([y + bar_h/2 for y in y_pos], plot1["Desa"], height=bar_h, label="Desa")
plt.yticks(list(y_pos), plot1["Provinsi"])
plt.xlabel("Garis Kemiskinan (Rupiah/Kapita/Bulan)")
plt.ylabel("Provinsi")
plt.title("Perbandingan Garis Kemiskinan Kota dan Desa per Provinsi (September 2021)")
plt.legend()
plt.tight_layout()
plt.show()

# Visual 2
top10 = data.nlargest(10, "Kota+Desa").sort_values("Kota+Desa", ascending=True)

plt.figure(figsize=(10, 6))
bars = plt.barh(top10["Provinsi"], top10["Kota+Desa"])
for bar in bars:
    width = bar.get_width()
    plt.text(width + 2000, bar.get_y() + bar.get_height()/2, f"{int(width)}", va="center")

plt.xlabel("Garis Kemiskinan Total (Kota+Desa)")
plt.ylabel("Provinsi")
plt.title("Top 10 Provinsi dengan Garis Kemiskinan Total Tertinggi (September 2021)")
plt.tight_layout()
plt.show()

# Visual 3
gap_plot = data.sort_values("Gap_Desa_Kota", ascending=True)

plt.figure(figsize=(12, 14))
bars = plt.barh(gap_plot["Provinsi"], gap_plot["Gap_Desa_Kota"])
plt.axvline(0, linestyle="--")
for bar in bars:
    width = bar.get_width()
    x_pos = width + 1500 if width >= 0 else width - 25000
    plt.text(x_pos, bar.get_y() + bar.get_height()/2, f"{int(width)}", va="center")

plt.xlabel("Selisih Desa - Kota")
plt.ylabel("Provinsi")
plt.title("Selisih Garis Kemiskinan Desa dan Kota per Provinsi (September 2021)")
plt.tight_layout()
plt.show()

# Visual 4
plt.figure(figsize=(8, 6))
plt.boxplot(
    [data["Kota"], data["Desa"], data["Kota+Desa"]],
    labels=["Kota", "Desa", "Kota+Desa"]
)
plt.ylabel("Garis Kemiskinan")
plt.title("Distribusi Garis Kemiskinan Kota, Desa, dan Total")
plt.tight_layout()
plt.show()