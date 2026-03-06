
# %%
import pandas as pd
from pathlib import Path

current_dir = Path.cwd()

if (current_dir / "tips.csv").exists():
    file_csv = current_dir / "tips.csv"
else:
    file_csv = current_dir.parent / "tips.csv"

data = pd.read_csv(file_csv)
display(data.head(10))
# %%
