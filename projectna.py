import os
import pandas as pd
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def normalize_name(name: str) -> str:
    return ''.join(ch for ch in str(name).lower() if ch.isalnum())


def find_column(columns, aliases):
    normalized = {normalize_name(col): col for col in columns}
    for alias in aliases:
        key = normalize_name(alias)
        if key in normalized:
            return normalized[key]
    return None


csv_path = "games.csv"
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"Файл {csv_path} не знайдено")

# Читаємо CSV спробуючи різні параметри
try:
    df = pd.read_csv(
        csv_path, 
        encoding='utf-8', 
        engine='python',
        on_bad_lines='warn'  # виводимо попередження замість пропуску
    )
except Exception as e:
    print(f"Помилка при читанні з параметрами: {e}")
    # Спробуємо базовий спосіб
    df = pd.read_csv(csv_path, encoding='utf-8')

# Встановлюємо типи даних для числових колонок
df["Peak CCU"] = pd.to_numeric(df["Peak CCU"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Estimated owners"] = pd.to_numeric(df["Estimated owners"], errors="coerce")

print("Перші рядки датасету:")
print(df.head(5).to_string())
print("\nСтовпці та типи даних:")
print(df.dtypes.to_string())
print("\nРозмір датасету:", df.shape)
print("\nКолонки:", df.columns.tolist())

name_col = "Name"
peak_col = "Peak CCU"
price_col = "Price"
copies_col = "Estimated owners"

print(f"\nВикористовуємо: name_col={name_col}, peak_col={peak_col}")
print(f"\nПримеры:")
print(df[[name_col, peak_col]].head(15).to_string())

if not name_col or not peak_col or not price_col:
    raise ValueError(
        f"Не вдалося знайти потрібні колонки. name={name_col}, peak={peak_col}, price={price_col}."
    )

peak_top = df.dropna(subset=[name_col, peak_col]).sort_values(peak_col, ascending=False).head(10)
price_high = df.dropna(subset=[name_col, price_col]).sort_values(price_col, ascending=False).head(10)
price_low = df.dropna(subset=[name_col, price_col]).sort_values(price_col, ascending=True).head(10)

if copies_col:
    copies_top = df.dropna(subset=[name_col, copies_col]).sort_values(copies_col, ascending=False).head(10)
else:
    copies_top = None

plt.figure(figsize=(12, 6))
plt.barh(peak_top[name_col].astype(str), peak_top[peak_col].astype(float), color="#4C78A8")
plt.gca().invert_yaxis()
plt.title("Top 10 ігор за Peak CCU")
plt.xlabel("Peak CCU")
plt.ylabel("Назва гри")
plt.tight_layout()
plt.savefig("peak_ccu_top10.png")
plt.close()

plt.figure(figsize=(12, 6))
plt.barh(price_high[name_col].astype(str), price_high[price_col].astype(float), color="#F58518")
plt.gca().invert_yaxis()
plt.title("Top 10 найдорожчих ігор")
plt.xlabel("Price")
plt.ylabel("Name")
plt.tight_layout()
plt.savefig("highest_price_top10.png")
plt.close()

plt.figure(figsize=(12, 6))
plt.barh(price_low[name_col].astype(str), price_low[price_col].astype(float), color="#54A24B")
plt.gca().invert_yaxis()
plt.title("Top 10 найдешевших ігор")
plt.xlabel("Price")
plt.ylabel("Name")
plt.tight_layout()
plt.savefig("lowest_price_top10.png")
plt.close()

if copies_top is not None:
    plt.figure(figsize=(12, 6))
    plt.barh(copies_top[name_col].astype(str), copies_top[copies_col].astype(float), color="#E45756")
    plt.gca().invert_yaxis()
    plt.title("Top 10 ігор за кількістю проданих копій")
    plt.xlabel("Copies bought")
    plt.ylabel("Name")
    plt.tight_layout()
    plt.savefig("copies_bought_top10.png")
    plt.close()

print("\nГрафіки створено:")
print("- peak_ccu_top10.png")
print("- highest_price_top10.png")
print("- lowest_price_top10.png")
if copies_top is not None:
    print("- copies_bought_top10.png")
