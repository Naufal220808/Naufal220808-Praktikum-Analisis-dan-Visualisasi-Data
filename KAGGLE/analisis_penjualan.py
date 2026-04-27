# 1. Import
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load data
data = pd.read_csv('KAGGLE/data/ecommerce.csv', sep='\t')

# 3. Cek data
print(data.head())
print(data.info())
print(data.isnull().sum())
print(data.columns)

# 4. Proses data
data['Order_Date'] = pd.to_datetime(data['Order_Date'])
data['Total_Sales'] = pd.to_numeric(data['Total_Sales'])
data['Ad_Budget'] = pd.to_numeric(data['Ad_Budget'])

# 5. Tren bulanan (SUDAH KAMU BUAT)
data['Month'] = data['Order_Date'].dt.to_period('M').astype(str)
monthly_sales = data.groupby('Month')['Total_Sales'].sum()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title('Tren Penjualan Bulanan')
plt.xticks(rotation=45)
plt.show()

# =========================================
# 🔥 TARUH HEATMAP DI SINI (PALING BAWAH)
# =========================================

correlation = data[['Total_Sales', 'Ad_Budget', 'Quantity', 'Price_Per_Unit']].corr()

plt.figure(figsize=(8,5))
sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title('Peta Korelasi Antar Variabel')
plt.show()
print("\n=== NILAI KORELASI ===")
print(correlation)