import json
import os

CONFIG_FILE = 'config.json'

def load_config():
    """
    Load configuration from file.

    Returns:
        dict: Configuration dictionary.
    """
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {'budget': 500.0, 'currency': 'USD'}

def save_config(config):
    """
    Save configuration to file.

    Args:
        config (dict): Configuration dictionary.
    """
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=4)

def get_budget():
    """
    Get the current monthly budget.

    Returns:
        float: Monthly budget.
    """
    config = load_config()
    return config.get('budget', 500.0)

def set_budget(budget):
    """
    Set the monthly budget.

    Args:
        budget (float): Monthly budget.
    """
    config = load_config()
    config['budget'] = budget
    save_config(config)

def get_currency():
    """
    Get the current currency.

    Returns:
        str: Currency code.
    """
    config = load_config()
    return config.get('currency', 'USD')

def set_currency(currency):
    """
    Set the currency.

    Args:
        currency (str): Currency code.
    """
    config = load_config()
    config['currency'] = currency
    save_config(config)
