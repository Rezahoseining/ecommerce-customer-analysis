# 🛒 E-commerce Customer Behavior & Funnel Analysis

> **Business Problem**: In a competitive e-commerce market, understanding where users drop off in the purchase journey is critical to increasing revenue and reducing customer acquisition costs.

This project analyzes real user behavior data to identify conversion bottlenecks and quantify opportunities for improvement.

---

## 🔍 Key Insights

- **Only ~3% of users who add items to cart complete a purchase** — revealing a major leakage point.
- **View-to-cart conversion is strong (~40%)**, but cart abandonment is the primary challenge.
- **If cart-to-purchase conversion improves by just 2 percentage points**, estimated **monthly revenue increases by ~18%**.

> 💡 **Recommendation**:  
> Implement cart recovery emails, simplify checkout, and offer limited-time discounts.

---

## 📊 Visualizations

### Customer Funnel
![Funnel](visuals/funnel_chart.png)

### Cohort Retention (Purchase Events)
![Retention](visuals/retention_heatmap.png)

---

## 🗂️ Project Structure

ecommerce-customer-analysis/
├── data/ # Raw dataset (from Kaggle)
├── notebooks/ # EDA & prototyping
├── src/ # Production analysis script
├── visuals/ # High-res charts (300 DPI)
├── output/ # Structured outputs (CSV)
├── README.md
├── requirements.txt
└── .gitignore

---

## ▶️ How to Run

1. **Download dataset** from [Kaggle](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store)  
   → Save as `data/ecommerce_behavior.csv`

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt

3. **Run analysis**:
   ```bash
    python src/analysis.py

4. **Output**:
    output/funnel_results.csv
    visuals/funnel_chart.png
    visuals/retention_heatmap.png

---

🛠️ Tech Stack
    Languages: Python
    Libraries: pandas, seaborn, matplotlib
    Methods: Funnel analysis, Cohort retention, Unique user tracking

Made with ❤️ by [Reza Hosseini] • [https://github.com/Rezahoseining]





