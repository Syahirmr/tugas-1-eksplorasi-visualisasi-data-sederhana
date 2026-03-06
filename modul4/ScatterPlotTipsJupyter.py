# %%
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# %%
# Ambil folder kerja saat ini
current_dir = Path.cwd()

# Kalau Jupyter dibuka dari folder utama
if (current_dir / "tips.csv").exists():
    file_csv = current_dir / "tips.csv"
# Kalau Jupyter dibuka dari dalam folder modul4
else:
    file_csv = current_dir.parent / "tips.csv"

print("Lokasi file CSV:", file_csv)

# %%
# Baca data
data = pd.read_csv(file_csv)

# %%
# Tampilkan 10 baris awal biar yakin datanya kebaca
display(data.head(10))

# %%
# Buat scatter plot
plt.title("Scatter Plot")
plt.xlabel("Day")
plt.ylabel("Tip")
plt.scatter(data["day"], data["tip"])
plt.show()