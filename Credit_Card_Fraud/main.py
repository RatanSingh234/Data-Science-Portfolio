import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: DATA GENERATION ---
print("💳 Generating Synthetic Credit Card Data...")
np.random.seed(42)
n = 5000
time = np.random.randint(0, 86400, n) # 1 दिन के सेकंड्स
amount = np.random.exponential(scale=100, size=n)
# 2% Fraud transactions
class_labels = np.random.choice([0, 1], size=n, p=[0.98, 0.02])
# Fraud amount high karte hain
amount = np.where(class_labels == 1, amount + np.random.randint(500, 2000, size=n), amount)

df = pd.DataFrame({'Time': time, 'Amount': amount, 'Class': class_labels})
df.to_csv('credit_card_data.csv', index=False)
print("✅ Data Created & Saved!")

# --- STEP 2: ANALYSIS ---
print("\n🔍 Starting Analysis...")
safe = df[df['Class'] == 0]
fraud = df[df['Class'] == 1]

print(f"Total Transactions: {len(df)}")
print(f"Fraud Cases Detected: {len(fraud)}")
print(f"Avg Amount (Safe): ${safe['Amount'].mean():.2f}")
print(f"Avg Amount (Fraud): ${fraud['Amount'].mean():.2f}")

# --- STEP 3: VISUALIZATION ---
plt.figure(figsize=(10, 6))
plt.scatter(safe['Time'], safe['Amount'], color='blue', label='Safe', alpha=0.5, s=15)
plt.scatter(fraud['Time'], fraud['Amount'], color='red', label='Fraud', marker='x', s=50)

plt.title("Fraud Detection: Transaction Amount Analysis")
plt.xlabel("Time (Seconds)")
plt.ylabel("Amount ($)")
plt.legend()
plt.grid(True, alpha=0.3)
print("📊 Graph Generated!")
plt.show()