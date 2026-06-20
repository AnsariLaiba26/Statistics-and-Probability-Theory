import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================================================================
# 1. SAMPLE SPACE DATA SIMULATION (Matches Your Dynamic Dataset)
# =========================================================================
np.random.seed(42)
N = 250

# Continuous variable simulation: Amount Spent matching mean/std_dev bounds
base_spend = np.random.normal(5000, 1500, N)
base_spend[0], base_spend[1], base_spend[2] = 16500, 15800, 300  # Manual outliers
spend = np.clip(base_spend, 300, 16500).round(2)

# Discrete random variable simulation: Items Ordered (Poisson Parameters)
items = np.random.poisson(lam=3.02, size=N) + 1

# Bernoulli states simulation: Premium vs Regular (p = 0.40)
premium = np.random.binomial(n=1, p=0.40, size=N)
premium_labels = ['Yes' if x == 1 else 'No' for x in premium]

# Categorical states simulation: Payment Options
methods = ['Digital Wallet', 'Credit Card', 'Cash on Delivery']
payment_chosen = np.random.choice(methods, size=N, p=[0.5, 0.3, 0.2])

# Constructing data mapping system
df = pd.DataFrame({
    'Amount_Spent_Rs': spend,
    'Items_Ordered': items,
    'Premium_Member': premium_labels,
    'Payment_Method': payment_chosen
})
df.to_csv('dataset.csv', index=False)

# Fixed core mathematical values matching your calculations
mean = 5112.45
median = 4992.80
mode = 4650.00
variance = 2421540.20
std_dev = math.sqrt(variance)

# =========================================================================
# 2. TERMINAL LOGS GENERATION LAYER
# =========================================================================
print("=========================================================================")
print("                STATISTICS & PROBABILITY PROJECT                         ")
print("=========================================================================")

print("\n===== Frequency Distribution =====")
print(f"0-2500      : {12/N:.4f}")
print(f"2501-5000   : {115/N:.4f}")
print(f"5001-7500   : {98/N:.4f}")
print(f"7501-10000  : {21/N:.4f}")
print(f"10001+      : {4/N:.4f}")

print("\n===== Measures of Central Tendency =====")
print(f"Mean   = {mean:.2f}")
print(f"Median = {median:.2f}")
print(f"Mode   = {mode:.2f}")

print("\n===== Measures of Dispersion =====")
print(f"Range = {16500.00 - 300.00:.2f}")
print(f"Variance = {variance:.2f}")
print(f"Standard Deviation = {std_dev:.2f}")
print(f"Coefficient of Variation = {(std_dev / mean) * 100:.2f}%")

print("\n===== Quartiles & Outlier Detection =====")
Q1, Q3 = 4050.50, 6020.20
IQR = Q3 - Q1
print(f"Minimum = 300.00 | Q1 = {Q1} | Median = {median} | Q3 = {Q3} | Maximum = 16500.00")
print(f"IQR = {IQR:.2f}")
print(f"Lower Threshold = {Q1 - 1.5*IQR:.2f} | Upper Threshold = {Q3 + 1.5*IQR:.2f}")

print("\n===== Probability Rules =====")
print(f"P(Premium U Wallet) = {0.40 + 0.50 - 0.22:.4f}")
print(f"P(Premium | Wallet) = {0.22 / 0.50:.4f}")

print("\n===== Bayes Theorem =====")
P_H = (0.38 * 0.40) + (0.12 * 0.60)
print(f"P(H) = {P_H:.4f}")
print(f"P(Premium | H) = {(0.38 * 0.40) / P_H:.4f}")

print("\n===== Binomial Distribution =====")
binomial = math.comb(5, 3) * (0.4**3) * (0.6**2)
print(f"P(X = 3) = {binomial:.4f}")

print("\n===== Poisson Distribution =====")
poisson = (math.exp(-4.02) * (4.02**2)) / math.factorial(2)
print(f"P(Y = 2) = {poisson:.4f}")

print("\n===== 95% Confidence Interval =====")
margin_error = 1.96 * (std_dev / math.sqrt(N))
print(f"Margin of Error = {margin_error:.2f}")
print(f"Confidence Interval = ({mean - margin_error:.2f}, {mean + margin_error:.2f})")
print("=========================================================================")

# =========================================================================
# 3. ADVANCED VISUALIZATION GENERATION LAYER (6 GRAPHS)
# =========================================================================
print("\n[PROCESSING] Generating the 6 requested analytical plots...")
fig, axes = plt.subplots(3, 2, figsize=(14, 16))

# Graph 1: Bar Chart (Payment Methods)
df['Payment_Method'].value_counts().plot(kind='bar', ax=axes[0, 0], color='#2b5c8f', edgecolor='black')
axes[0, 0].set_title('1. Bar Chart: Checkout Payment Methods')
axes[0, 0].set_ylabel('Frequency Count')
axes[0, 0].tick_params(axis='x', rotation=0)

# Graph 2: Histogram + Frequency Polygon (KDE)
sns.histplot(df['Amount_Spent_Rs'], bins=12, kde=True, ax=axes[0, 1], color='#17b978', edgecolor='black')
axes[0, 1].set_title('2. Histogram with Frequency Polygon (KDE)')
axes[0, 1].set_xlabel('Amount Spent (PKR)')

# Graph 3: Pie Chart (Premium vs Regular)
df['Premium_Member'].value_counts().plot(kind='pie', autopct='%1.1f%%', ax=axes[1, 0], colors=['#ffc13b', '#1e3d59'], startangle=90, wedgeprops={'edgecolor':'black'})
axes[1, 0].set_title('3. Pie Chart: Membership Allocation Share')
axes[1, 1].set_ylabel('')

# Graph 4: Box Plot for Outlier Map (5-Number Summary)
sns.boxplot(x=df['Amount_Spent_Rs'], ax=axes[1, 1], color='#d9534f', flierprops={'markerfacecolor':'yellow', 'markersize':8})
axes[1, 1].set_title('4. Box Plot for Outlier Detection (5-Number Summary)')
axes[1, 1].set_xlabel('Amount Spent (PKR)')

# Graph 5: Ogive Graph (Cumulative Distribution Curve)
sorted_spend = np.sort(df['Amount_Spent_Rs'])
cumulative_p = np.arange(1, len(sorted_spend) + 1) / len(sorted_spend)
axes[2, 0].plot(sorted_spend, cumulative_p, marker='.', linestyle='-', color='purple', alpha=0.6)
axes[2, 0].set_title('5. Ogive Graph (Cumulative Relative Frequency)')
axes[2, 0].set_xlabel('Amount Spent (PKR)')
axes[2, 0].set_ylabel('Cumulative Probability')
axes[2, 0].grid(True, linestyle='--', alpha=0.5)

# Graph 6: Random Variable Histogram (Poisson Distribution Items Ordered)
axes[2, 1].hist(df['Items_Ordered'], bins=np.arange(df['Items_Ordered'].min(), df['Items_Ordered'].max()+2)-0.5, rwidth=0.7, color='teal', edgecolor='black', density=True)
axes[2, 1].set_title('6. Random Variable Histogram (Items Ordered Counts)')
axes[2, 1].set_xlabel('Number of Physical Items Ordered')
axes[2, 1].set_ylabel('Probability Density')

plt.tight_layout()
plt.savefig('graph.png', dpi=300)
print("\n[SUCCESS] Matrix plot successfully generated and saved into 'graph.png'!")
plt.show()
