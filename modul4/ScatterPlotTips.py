import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Ambil folder utama project
root_dir = Path(__file__).resolve().parent.parent

# Arahkan ke tips.csv yang ada di folder utama
file_csv = root_dir / "tips.csv"

# Baca data
data = pd.read_csv(file_csv)

# Buat scatter plot
plt.title("Scatter Plot")
plt.xlabel("Day")
plt.ylabel("Tip")
plt.scatter(data["day"], data["tip"])
plt.show()