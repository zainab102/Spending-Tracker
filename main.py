import pandas as pd
from categories import assign_categories
from analysis import (
    load_and_prepare_data,
    group_by_month,
    plot_spending_trend,
    plot_top_categories,
    detect_anomalies,
    export_monthly_report,
    plot_budget_comparison
)
from config import get_budget, set_budget, get_currency
from tips import generate_savings_tips, get_encouragement
import matplotlib.pyplot as plt
import logging

# Set up logging
logging.basicConfig(filename='spending_tracker.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def print_ascii_art():
    print("""
    ███████╗██████╗ ███████╗███╗   ██╗██████╗ ██╗███╗   ██╗ ██████╗
    ██╔════╝██╔══██╗██╔════╝████╗  ██║██╔══██╗██║████╗  ██║██╔════╝
    ███████╗██████╔╝█████╗  ██╔██╗ ██║██║  ██║██║██╔██╗ ██║██║  ███╗
    ╚════██║██╔═══╝ ██╔══╝  ██║╚██╗██║██║  ██║██║██║╚██╗██║██║   ██║
    ███████║██║     ███████╗██║ ╚████║██████╔╝██║██║ ╚████║╚██████╔╝
    ╚══════╝╚═╝     ╚══════╝╚═╝  ╚═══╝╚═════╝ ╚═╝╚═╝  ╚═══╝ ╚═════╝
    """)

def show_menu():
    print("\n" + "="*50)
    print("🎯 SPENDING TRACKER MENU 🎯")
    print("="*50)
    print("1. 📊 Analyze Spending Data")
    print("2. 💰 Set Monthly Budget")
    print("3. 📈 View Spending Trends")
    print("4. 🏆 View Top Categories")
    print("5. 🚨 Check for Anomalies")
    print("6. 📄 Export Monthly Report")
    print("7. 💡 Get Savings Tips")
    print("8. 🔄 Load New Data File")
    print("9. ➕ Add New Transaction")
    print("10. ❌ Exit")
    print("="*50)

def main():
    print_ascii_art()
    print("🎉 Welcome to the Professional Spending Tracker App! 🎉")
    print("Let's take control of your finances in a fun and insightful way.\n")

    logging.info("App started")

    df = None
    monthly_df = None
    file_path = 'sample_data.csv'

    while True:
        show_menu()
        try:
            choice = input("Choose an option (1-9): ").strip()
        except KeyboardInterrupt:
            print("\n👋 Thanks for using Spending Tracker! Goodbye!")
            break

        if choice == '1':
            # Load and analyze data
            try:
                df = load_and_prepare_data(file_path)
                df = assign_categories(df)
                monthly_df = group_by_month(df)
                print("📊 Data loaded and analyzed successfully!")
                print(f"💡 Quick Summary: {len(df)} transactions, Total: ${df['Amount'].sum():.2f}")
                logging.info(f"Data analyzed: {len(df)} transactions")
            except FileNotFoundError:
                print("❌ Data file not found. Please load a valid CSV file.")
            except Exception as e:
                print(f"❌ Error loading data: {e}")
                logging.error(f"Error loading data: {e}")

        elif choice == '2':
            # Set budget
            try:
                budget = float(input("Enter your monthly budget: $"))
                set_budget(budget)
                print(f"💰 Budget set to ${budget:.2f}")
                logging.info(f"Budget set to {budget}")
            except ValueError:
                print("❌ Invalid budget amount. Please enter a number.")

        elif choice == '3':
            # View spending trends
            if monthly_df is not None:
                print("📈 Generating spending trend chart...")
                plot_spending_trend(monthly_df)
                budget = get_budget()
                print("💸 Budget comparison:")
                plot_budget_comparison(monthly_df, budget)
                logging.info("Spending trend viewed")
            else:
                print("❌ Please analyze data first (option 1).")

        elif choice == '4':
            # View top categories
            if df is not None:
                print("🏆 Generating top categories chart...")
                plot_top_categories(df)
                logging.info("Top categories viewed")
            else:
                print("❌ Please analyze data first (option 1).")

        elif choice == '5':
            # Check for anomalies
            if df is not None:
                df_anom = detect_anomalies(df)
                anomalies = df_anom[df_anom['Anomaly']]
                if not anomalies.empty:
                    print(f"🚨 Detected {len(anomalies)} potential anomalies:")
                    for _, row in anomalies.iterrows():
                        print(f"  - {row['Description']}: ${row['Amount']:.2f}")
                else:
                    print("✅ No anomalies detected!")
                logging.info(f"Anomalies checked: {len(anomalies)} found")
            else:
                print("❌ Please analyze data first (option 1).")

        elif choice == '6':
            # Export report
            if df is not None:
                latest_month = str(df['Month'].max())
                export_monthly_report(df, latest_month)
                logging.info(f"Report exported for {latest_month}")
            else:
                print("❌ Please analyze data first (option 1).")

        elif choice == '7':
            # Get savings tips
            if df is not None:
                high_cats = df.groupby('Category')['Amount'].sum().nlargest(3).index.tolist()
                tips = generate_savings_tips(high_cats)
                print("💡 Personalized Savings Tips:")
                for i, tip in enumerate(tips, 1):
                    print(f"{i}. {tip}")
                print(f"\n{get_encouragement()}")
                logging.info("Savings tips generated")
            else:
                print("❌ Please analyze data first (option 1).")

        elif choice == '8':
            # Load new data file
            file_path = input("Enter the path to your CSV file: ").strip()
            print(f"📁 Data file set to: {file_path}")
            logging.info(f"New data file set: {file_path}")

        elif choice == '9':
            print("👋 Thanks for using Spending Tracker! Goodbye!")
            logging.info("App exited")
            break

        else:
            print("❌ Invalid choice. Please select 1-9.")

if __name__ == "__main__":
    main()
