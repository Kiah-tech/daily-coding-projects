CATEGORY_KEYWORDS = {
    "Food": [
        "coffee", "starbucks", "restaurant", "pizza",
        "burger", "groceries", "lunch", "dinner"
    ],

    "Transportation": [
        "uber", "lyft", "taxi", "bus", "train",
        "subway", "gas", "parking"
    ],

    "Subscriptions": [
        "netflix", "spotify", "hulu", "youtube",
        "subscription", "disney"
    ],

    "Clothing": [
        "shoes", "sneakers", "shirt", "pants",
        "jacket", "dress"
    ],

    "Entertainment": [
        "movie", "cinema", "concert", "game",
        "bowling", "museum"
    ],

    "Health & Personal Care": [
        "pharmacy", "medicine", "doctor", "gym",
        "shampoo", "skincare"
    ]
}

def suggest_category(description: str):
    description = description.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in description:
                return category

    return None