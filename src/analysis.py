# src/analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# تنظیمات ظاهری
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 300
sns.set_style("whitegrid")
sns.set_palette("muted")

def load_data(filepath, nrows=None):
    """بارگذاری داده‌ها با تبدیل ستون زمان"""
    df = pd.read_csv(filepath, nrows=100000)
    # df = pd.read_csv(filepath, nrows=nrows)
    df['event_time'] = pd.to_datetime(df['event_time'])
    return df

def funnel_analysis(df):
    """تحلیل فانل خرید: view → cart → purchase"""
    total_users = df['user_id'].nunique()
    
    views = df[df['event_type'] == 'view']['user_id'].nunique()
    carts = df[df['event_type'] == 'cart']['user_id'].nunique()
    purchases = df[df['event_type'] == 'purchase']['user_id'].nunique()
    
    funnel = pd.DataFrame({
        'step': ['View', 'Cart', 'Purchase'],
        'users': [views, carts, purchases],
        'conversion_from_prev': [
            None,
            round(carts / views * 100, 2) if views > 0 else 0,
            round(purchases / carts * 100, 2) if carts > 0 else 0
        ]
    })
    
    # ذخیره در پوشه‌ی output
    os.makedirs('output', exist_ok=True)
    funnel.to_csv('output/funnel_results.csv', index=False)
    print("✅ نتایج فانل در 'output/funnel_results.csv' ذخیره شد.")
    
    # رسم نمودار فانل
    plt.figure(figsize=(8, 5))
    ax = sns.barplot(data=funnel, x='step', y='users', palette='viridis')
    plt.title('Customer Funnel: View → Cart → Purchase', fontsize=14, fontweight='bold')
    plt.ylabel('تعداد کاربران منحصربه‌فرد')
    
    for i, v in enumerate(funnel['users']):
        plt.text(i, v + v*0.01, f'{v:,}', ha='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    os.makedirs('visuals', exist_ok=True)
    plt.savefig('visuals/funnel_chart.png', bbox_inches='tight')
    print("✅ نمودار فانل در 'visuals/funnel_chart.png' ذخیره شد.")
    plt.show()

def retention_heatmap(df):
    """تحلیل Cohort و رسم Heatmap Retention"""
    df['date'] = df['event_time'].dt.date
    user_first_day = df.groupby('user_id')['date'].min().rename('first_day')
    df = df.merge(user_first_day, on='user_id')
    df['cohort_index'] = (pd.to_datetime(df['date']) - pd.to_datetime(df['first_day'])).dt.days

    # فقط رویدادهای خرید
    purchase_df = df[df['event_type'] == 'purchase']
    retention_matrix = purchase_df.groupby(['first_day', 'cohort_index'])['user_id'].nunique().unstack(fill_value=0)

    # رسم Heatmap
    plt.figure(figsize=(12, 6))
    sns.heatmap(retention_matrix.T, cmap='Blues', annot=True, fmt='g', cbar_kws={'label': 'Unique Users'})
    plt.title('Cohort Analysis: User Retention (Purchase Events)', fontweight='bold')
    plt.xlabel('First Active Date')
    plt.ylabel('Days Since First Activity')
    plt.tight_layout()
    plt.savefig('visuals/retention_heatmap.png', dpi=300, bbox_inches='tight')
    print("✅ نمودار retention در 'visuals/retention_heatmap.png' ذخیره شد.")
    plt.show()

if __name__ == "__main__":
    DATA_PATH = "data/ecommerce_behavior.csv"
    
    if not os.path.exists(DATA_PATH):
        print(f"❌ خطا: فایل داده در '{DATA_PATH}' یافت نشد.")
        print("💡 لطفاً دیتاست را از Kaggle دانلود و در پوشه‌ی data قرار دهید.")
    else:
        # بارگذاری با 100,000 سطر برای سرعت (اختیاری)
        df = load_data(DATA_PATH, nrows=100000)
        print(f"✅ داده‌ها بارگذاری شدند. تعداد ردیف‌ها: {len(df):,}")
        
        funnel_analysis(df)
        retention_heatmap(df)