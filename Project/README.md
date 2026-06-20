# Statistics & Probability — Individual Project
### Digital Marketplace Customer Spending Analysis  |  N = 250

---

## Problem Statement

An online shopping platform wants to understand customer spending behavior and answer:

> **If a customer is a High Spender (> PKR 6,000), what is the probability they are a Premium Member?**

---

## Statistical Concepts Covered

| # | Concept |
|---|---------|
| 1 | Frequency Distribution (Relative & Cumulative) |
| 2 | Bar Chart, Histogram, Frequency Polygon |
| 3 | Pie Chart, Ogive |
| 4 | Shape of Data — Skewness |
| 5 | Mean, Median, Mode |
| 6 | Range, Variance, Standard Deviation |
| 7 | Coefficient of Variation |
| 8 | Quartiles (Q1, Q2, Q3) & 5-Number Summary |
| 9 | Outlier Detection — IQR Method & Box Plot |
| 10 | Sample Space |
| 11 | Contingency Table (Joint & Marginal Probability) |
| 12 | Addition Rule |
| 13 | Multiplication Rule |
| 14 | Conditional Probability |
| 15 | Independence Test |
| 16 | Law of Total Probability |
| 17 | Bayes' Theorem |
| 18 | Random Variable & Random Variable Histogram |
| 19 | Bernoulli Trial |
| 20 | Binomial Distribution |
| 21 | Poisson Distribution |
| 22 | Normal Distribution |
| 23 | 95% Confidence Interval |

---

## Key Results

```
Mean Spending            :  PKR 5,112.45
Standard Deviation       :  PKR 1,556.13
Skewness                 :  +0.684  (Right-Skewed)
IQR                      :  PKR 1,969.70
Outliers                 :  PKR 300 (low) | PKR 14,200 / 15,800 / 16,500 (high)

P(Premium | High Spend)  =  0.6786  =  67.86%   [Bayes' Theorem]
P(X=3) Binomial (n=5)    =  0.2304
P(Y=2) Poisson (l=4.02)  =  0.1451
95% CI for mean          :  ( PKR 4,919.55 , PKR 5,305.35 )
```

---

## How to Run

```bash
pip install numpy pandas matplotlib seaborn scipy
python analysis.py
```

The script:
1. Generates and saves `dataset.csv`
2. Prints all calculations to the terminal (Sections A – N)
3. Saves a 6-panel graph to `screenshots/graph.png`

---

## Repository Structure

```
Statistics-Project/
│
├── analysis.py
├── dataset.csv
├── Report.docx
├── Report.pdf
├── screenshots/
│   ├── output1.png
│   └── graph.png
└── README.md
```

---

*Course: Statistics & Probability | Language: Python*
