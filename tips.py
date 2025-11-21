import random

def generate_savings_tips(high_categories):
    """
    Generate personalized savings tips based on high-spending categories.

    Args:
        high_categories (list): List of high-spending categories.

    Returns:
        list: List of tips.
    """
    tips = {
        'Groceries': [
            "Plan your meals ahead to reduce impulse buys at the grocery store.",
            "Use coupons and shop sales to save on groceries.",
            "Buy generic brands instead of name brands for similar quality."
        ],
        'Online Shopping': [
            "Set a 24-hour waiting period before making online purchases.",
            "Unsubscribe from promotional emails to reduce temptation.",
            "Compare prices across multiple sites before buying."
        ],
        'Dining Out': [
            "Cook at home more often and treat dining out as a special occasion.",
            "Look for happy hour deals or early bird specials.",
            "Share dishes or order appetizers instead of entrees."
        ],
        'Transportation': [
            "Use public transportation or carpool to save on gas.",
            "Maintain your vehicle properly to improve fuel efficiency.",
            "Walk or bike for short distances."
        ],
        'Entertainment': [
            "Explore free local events and activities.",
            "Use library resources for books, movies, and games.",
            "Host potlucks or game nights at home instead of going out."
        ],
        'Utilities': [
            "Turn off lights and unplug electronics when not in use.",
            "Adjust thermostat settings to save on energy bills.",
            "Fix leaky faucets and use energy-efficient appliances."
        ],
        'Health': [
            "Shop around for the best prices on medications.",
            "Use preventive care to avoid costly medical bills.",
            "Maintain a healthy lifestyle to reduce healthcare costs."
        ]
    }

    selected_tips = []
    for category in high_categories:
        if category in tips:
            selected_tips.extend(random.sample(tips[category], min(2, len(tips[category]))))

    if not selected_tips:
        selected_tips = [
            "Track your expenses regularly to identify spending patterns.",
            "Set specific financial goals to stay motivated.",
            "Automate savings transfers to build wealth over time."
        ]

    return selected_tips[:5]  # Return up to 5 tips

def get_encouragement():
    """
    Get a random encouraging message.

    Returns:
        str: Encouraging message.
    """
    encouragements = [
        "You're doing great! Keep up the good work with your finances. 💪",
        "Every small step towards better spending habits counts! 🌟",
        "Financial freedom is within your reach. Stay focused! 🎯",
        "You're building a brighter financial future. Proud of you! 😊",
        "Consistency is key. You're on the right path! 🚀"
    ]
    return random.choice(encouragements)
