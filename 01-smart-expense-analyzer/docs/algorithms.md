# Kiah SmartSpend - Algorithms

## 1. Overview

Kiah SmartSpend will use algorithms to organize expenses, calculate spending summaries, and suggest expense categories.

The application will use Python dictionaries (hash maps) to efficiently group and calculate expenses by category.

The main algorithms include:

- Expense aggregation by category.
- Daily, weekly, and monthly spending calculations.
- Identifying the highest-spending category.
- Automatic category suggestions based on expense descriptions.
- Rule-based companion reactions.

## 2. Expense Aggregation Using Hash Maps

The application will use Python dictionaries (hash maps) to calculate spending totals by category.

### How It Works

1. Retrieve expenses from the database.
2. Create an empty dictionary.
3. Iterate through each expense.
4. Use the expense category as the dictionary key.
5. Add the expense amount to the category's existing total.
6. If the category does not exist, initialize it with the expense amount.

### Example

Input expenses:

| Description | Amount | Category |
|---|---:|---|
| Coffee | $8.50 | Food |
| Lunch | $15.00 | Food |
| Subway | $2.90 | Transportation |

Expected dictionary:

{
  "Food": 23.50,
  "Transportation": 2.90
}

### Time Complexity

The aggregation algorithm has an average time complexity of O(N), where N represents the number of expenses.

Each expense is processed once, and dictionary lookups and updates take O(1) average time.

## 3. Identifying the Highest-Spending Category

After calculating spending totals by category, the application will identify the category with the highest total.

### How It Works

1. Retrieve the aggregated category totals.
2. Check each category's spending amount.
3. Compare the amounts.
4. Keep track of the category with the highest amount.
5. Return the category name and its total.

### Example

Input dictionary:

{
  "Food": 23.50,
  "Transportation": 2.90,
  "Entertainment": 45.00
}

Expected result:

- Highest-spending category: Entertainment
- Total: $45.00

### Time Complexity

The algorithm has a time complexity of O(K), where K represents the number of categories.

## 4. Automatic Category Suggestions

The application will use keyword matching to suggest an expense category based on its description.

### How It Works

1. The user enters an expense description.
2. Convert the description to lowercase.
3. Compare the description against predefined category keywords.
4. If a keyword matches, suggest its associated category.
5. Allow the user to accept or change the suggestion.
6. If no suitable match is found, ask the user to select a category manually.

### Example

| Expense Description | Suggested Category |
|---|---|
| Starbucks coffee | Food |
| Subway ride | Transportation |
| Netflix subscription | Subscriptions |
| New jacket | Clothing |

### Example Keyword Dictionary

The application will maintain a dictionary containing categories and their associated keywords.

### Limitations

Keyword matching may not always identify the correct category. The user will always be able to review and change the suggested category.

## 5. Spending Summaries

The application will calculate spending totals for different time periods using stored expense records.

### How It Works

1. Retrieve expenses from the database.
2. Filter expenses based on the selected date range.
3. Add together the amounts of the matching expenses.
4. Return the calculated spending total.

### Summary Types

- **Daily:** Total spending for a selected day.
- **Weekly:** Total spending for a selected week.
- **Monthly:** Total spending for a selected month.

### Time Complexity

Calculating a spending summary by iterating through N retrieved expenses takes O(N) time.

## 6. Rule-Based Companion Reactions

The companion will respond to the user's spending activity using predefined rules.

The Companion Service will receive spending information from the Analytics Service and use it to select an appropriate message and expression.

### How It Works

1. Receive spending information from the Analytics Service.
2. Evaluate predefined conditions.
3. Select a matching companion reaction.
4. Return a message and expression to the frontend.
5. Display the reaction alongside the companion's artwork.

### Example Reactions

| Situation | Companion Reaction |
|---|---|
| User adds a new expense | Acknowledges the new expense |
| User has no recorded expenses today | Displays a welcoming message |
| Food is the highest-spending category | Comments on Food spending |
| User spends less than the previous day | Displays a celebratory message |

### Implementation

The first version will use simple conditional statements and predefined messages rather than artificial intelligence.


