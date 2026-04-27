
# Keywords mapped to categories
CATEGORY_KEYWORDS = {
    "Food": ["food", "pizza", "burger", "coffee", "restaurant", "snack", "lunch", "dinner"],
    "Transport": ["bus", "train", "uber", "taxi", "petrol", "fuel", "auto", "metro"],
    "Shopping": ["clothes", "amazon", "flipkart", "shopping", "mall"],
    "Bills": ["electricity", "water", "internet", "bill", "recharge", "wifi"],
    "Entertainment": ["movie", "netflix", "game", "concert"],
    "Health": ["medicine", "doctor", "hospital", "pharmacy"],
    "Education": ["book", "course", "fees", "tuition"],
}


#Predict category function
def predict_category(description):
    """
    Predict category based on keywords in description
    """
    if not description:
        return "Other"

    description = description.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for word in keywords:
            if word in description:
                return category

    return "Other"