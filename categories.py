import pandas as pd

def categorize_transaction(description):
    """
    Categorize a transaction based on its description.

    Args:
        description (str): The transaction description.

    Returns:
        str: The category name.
    """
    description = description.lower()
    if any(word in description for word in ['grocery', 'store', 'supermarket']):
        return 'Groceries'
    elif any(word in description for word in ['amazon', 'online', 'purchase']):
        return 'Online Shopping'
    elif any(word in description for word in ['coffee', 'cafe', 'starbucks']):
        return 'Dining Out'
    elif any(word in description for word in ['gas', 'station', 'fuel']):
        return 'Transportation'
    elif any(word in description for word in ['restaurant', 'dinner', 'lunch']):
        return 'Dining Out'
    elif any(word in description for word in ['subscription', 'netflix', 'spotify']):
        return 'Entertainment'
    elif any(word in description for word in ['pharmacy', 'drug', 'medical']):
        return 'Health'
    elif any(word in description for word in ['electricity', 'bill', 'utility']):
        return 'Utilities'
    elif any(word in description for word in ['internet', 'phone']):
        return 'Utilities'
    elif any(word in description for word in ['movie', 'theater', 'cinema']):
        return 'Entertainment'
    else:
        return 'Other'

def assign_categories(df):
    """
    Assign categories to all transactions in the DataFrame.

    Args:
        df (pd.DataFrame): The transactions DataFrame.

    Returns:
        pd.DataFrame: DataFrame with added 'Category' column.
    """
    df['Category'] = df['Description'].apply(categorize_transaction)
    return df
