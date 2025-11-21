import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

def load_and_prepare_data(file_path):
    """
    Load CSV data and prepare it for analysis.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        pd.DataFrame: Prepared DataFrame.
    """
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    df['Amount'] = df['Amount'].abs()  # Assuming amounts are negative for expenses
    return df

def group_by_month(df):
    """
    Group spending by month.

    Args:
        df (pd.DataFrame): The transactions DataFrame.

    Returns:
        pd.DataFrame: Monthly spending summary.
    """
    monthly = df.groupby('Month')['Amount'].sum().reset_index()
    monthly['Month'] = monthly['Month'].astype(str)
    return monthly

def plot_spending_trend(monthly_df):
    """
    Plot spending trend over time.

    Args:
        monthly_df (pd.DataFrame): Monthly spending data.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(monthly_df['Month'], monthly_df['Amount'], marker='o', color='skyblue', linewidth=2)
    plt.title('📈 Monthly Spending Trend', fontsize=16)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Total Spending ($)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_top_categories(df, top_n=5):
    """
    Plot top spending categories.

    Args:
        df (pd.DataFrame): The transactions DataFrame.
        top_n (int): Number of top categories to display.
    """
    category_spending = df.groupby('Category')['Amount'].sum().sort_values(ascending=False).head(top_n)
    plt.figure(figsize=(8, 6))
    category_spending.plot(kind='bar', color='lightcoral')
    plt.title(f'🏆 Top {top_n} Spending Categories', fontsize=16)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Total Spending ($)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def detect_anomalies(df, threshold=2):
    """
    Detect spending anomalies using z-score.

    Args:
        df (pd.DataFrame): The transactions DataFrame.
        threshold (float): Z-score threshold for anomalies.

    Returns:
        pd.DataFrame: DataFrame with anomaly flags.
    """
    mean = df['Amount'].mean()
    std = df['Amount'].std()
    df['Z_Score'] = np.abs((df['Amount'] - mean) / std)
    df['Anomaly'] = df['Z_Score'] > threshold
    return df

def export_monthly_report(df, month, output_path='monthly_report.csv'):
    """
    Export a monthly spending report.

    Args:
        df (pd.DataFrame): The transactions DataFrame.
        month (str): Month in 'YYYY-MM' format.
        output_path (str): Path to save the report.
    """
    monthly_data = df[df['Month'] == month]
    monthly_data.to_csv(output_path, index=False)
    print(f"📄 Monthly report for {month} exported to {output_path}")

def plot_budget_comparison(monthly_df, budget):
    """
    Plot monthly spending vs budget.

    Args:
        monthly_df (pd.DataFrame): Monthly spending data.
        budget (float): Monthly budget.
    """
    plt.figure(figsize=(10, 6))
    bars = plt.bar(monthly_df['Month'], monthly_df['Amount'], color='skyblue', alpha=0.7)
    plt.axhline(y=budget, color='red', linestyle='--', linewidth=2, label=f'Budget: ${budget:.2f}')
    plt.title('💸 Monthly Spending vs Budget', fontsize=16)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Amount ($)', fontsize=12)
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('budget_comparison.png')
    plt.close()

    # Add budget status
    for month, amount in zip(monthly_df['Month'], monthly_df['Amount']):
        if amount > budget:
            print(f"⚠️  {month}: Over budget by ${amount - budget:.2f}")
        else:
            print(f"✅ {month}: Under budget by ${budget - amount:.2f}")
