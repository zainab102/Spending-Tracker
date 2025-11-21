# 💰 Spending Tracker

A professional, web-based spending tracker application built with Flask, Pandas, and Matplotlib. Track your expenses, categorize transactions automatically, analyze spending patterns, and get personalized savings tips!

## ✨ Features

- **📊 Web-Based Interface**: Beautiful, responsive UI with Bootstrap
- **📁 CSV Import**: Easy upload and automatic data processing
- **🏷️ Smart Categorization**: Automatic transaction categorization using keywords
- **📈 Monthly Analysis**: Time-series spending trends and insights
- **🏆 Category Insights**: Top spending categories with interactive charts
- **🚨 Anomaly Detection**: Statistical outlier identification
- **💰 Budget Management**: Set and track monthly budgets
- **💡 Smart Tips**: Personalized savings recommendations
- **📄 Report Export**: Download monthly spending reports as CSV files

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/zainab102/Spending-Tracker.git
   cd Spending-Tracker
   ```

2. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open in browser:**
   Navigate to http://127.0.0.1:8000

## 📖 Usage

### Adding Transactions
- Use the "Add Transaction" form on the home page
- Or upload a CSV file with columns: Date, Description, Amount

### Viewing Analytics
- Click "View Analytics" to see interactive charts
- Explore spending trends, category breakdowns, and anomalies

### Managing Budget
- Set your monthly budget on the home page
- Track progress against your spending goals

### Exporting Reports
- Generate monthly reports from the analytics page
- Download as CSV for further analysis

## 📁 Project Structure

```
spending_tracker/
├── app.py                 # Main Flask application
├── analysis.py           # Data analysis and visualization
├── categories.py         # Transaction categorization logic
├── config.py             # Budget and settings management
├── tips.py               # Savings tips and recommendations
├── main.py               # Terminal-based version
├── requirements.txt      # Python dependencies
├── sample_data.csv       # Example spending data
├── templates/
│   ├── index.html        # Home page
│   └── analytics.html    # Analytics dashboard
└── .gitignore
```

## 🛠️ Technologies Used

- **Backend:** Flask, Python
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib
- **Frontend:** HTML, CSS, Bootstrap
- **Statistics:** SciPy

## 📊 Sample Data Format

Your CSV file should have these columns:
```csv
Date,Description,Amount
2023-01-01,Grocery Store,-50.00
2023-01-02,Amazon Purchase,-25.50
2023-01-03,Coffee Shop,-5.00
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🎯 Future Enhancements

- [ ] User authentication and data persistence
- [ ] Multiple currency support
- [ ] Advanced budgeting features
- [ ] Mobile app version
- [ ] Integration with bank APIs
- [ ] Email notifications for budget alerts

---

Made with ❤️ for better financial awareness!
