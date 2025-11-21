from flask import Flask, render_template, request, redirect, url_for, jsonify, flash, send_file
import pandas as pd
import os
from categories import assign_categories
from analysis import (
    load_and_prepare_data,
    group_by_month,
    detect_anomalies,
    export_monthly_report
)
from config import get_budget, set_budget
from tips import generate_savings_tips, get_encouragement
import logging
import io

app = Flask(__name__)
app.secret_key = 'spending_tracker_secret_key'

# Global data storage (in production, use database)
data_df = None
monthly_df = None

logging.basicConfig(filename='spending_tracker_web.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    global data_df, monthly_df
    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        flash('No selected file')
        return redirect(request.url)
    if file and file.filename.endswith('.csv'):
        try:
            # Save uploaded file temporarily
            file_path = os.path.join('uploads', file.filename)
            os.makedirs('uploads', exist_ok=True)
            file.save(file_path)

            # Load and process data
            data_df = load_and_prepare_data(file_path)
            data_df = assign_categories(data_df)
            monthly_df = group_by_month(data_df)

            flash('Data uploaded and processed successfully!')
            logging.info(f"Data uploaded: {len(data_df)} transactions")
        except Exception as e:
            flash(f'Error processing file: {str(e)}')
            logging.error(f"Error uploading file: {str(e)}")
    else:
        flash('Please upload a CSV file')
    return redirect(url_for('index'))

@app.route('/add_transaction', methods=['POST'])
def add_transaction():
    global data_df, monthly_df
    if data_df is None:
        flash('Please upload data first')
        return redirect(url_for('index'))

    try:
        date = request.form['date']
        description = request.form['description']
        amount = float(request.form['amount'])

        new_row = pd.DataFrame({'Date': [date], 'Description': [description], 'Amount': [amount]})
        data_df = pd.concat([data_df, new_row], ignore_index=True)
        data_df = assign_categories(data_df)
        monthly_df = group_by_month(data_df)

        flash('Transaction added successfully!')
        logging.info(f"Transaction added: {description} - ${amount}")
    except Exception as e:
        flash(f'Error adding transaction: {str(e)}')
        logging.error(f"Error adding transaction: {str(e)}")

    return redirect(url_for('index'))

@app.route('/set_budget', methods=['POST'])
def set_budget_route():
    try:
        budget = float(request.form['budget'])
        set_budget(budget)
        flash(f'Budget set to ${budget:.2f}')
        logging.info(f"Budget set to {budget}")
    except ValueError:
        flash('Invalid budget amount')
    return redirect(url_for('index'))

@app.route('/api/trend')
def api_trend():
    if monthly_df is None:
        return jsonify({'error': 'No data available'})
    return jsonify({
        'labels': monthly_df['Month'].tolist(),
        'values': monthly_df['Amount'].tolist()
    })

@app.route('/api/categories')
def api_categories():
    if data_df is None:
        return jsonify({'error': 'No data available'})
    categories = data_df.groupby('Category')['Amount'].sum().sort_values(ascending=False).head(5)
    return jsonify({
        'labels': categories.index.tolist(),
        'values': categories.values.tolist()
    })

@app.route('/api/anomalies')
def api_anomalies():
    if data_df is None:
        return jsonify({'error': 'No data available'})
    df_anom = detect_anomalies(data_df)
    anomalies = df_anom[df_anom['Anomaly']]
    return jsonify({
        'anomalies': anomalies[['Description', 'Amount']].to_dict('records')
    })

@app.route('/api/tips')
def api_tips():
    if data_df is None:
        return jsonify({'tips': ['Upload your spending data to get personalized tips!']})
    high_cats = data_df.groupby('Category')['Amount'].sum().nlargest(3).index.tolist()
    tips = generate_savings_tips(high_cats)
    return jsonify({'tips': tips})

@app.route('/api/export')
def api_export():
    if data_df is None:
        return jsonify({'error': 'No data available'})
    latest_month = str(data_df['Month'].max())
    export_monthly_report(data_df, latest_month, 'temp_report.csv')
    try:
        return send_file('temp_report.csv', as_attachment=True, download_name=f'spending_report_{latest_month}.csv')
    except FileNotFoundError:
        return jsonify({'error': 'Report generation failed'})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
