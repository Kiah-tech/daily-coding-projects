# Kiah SmartSpend - API Design

## 1. API Overview

Kiah SmartSpend will use a REST API built with Python and FastAPI.

The API will allow the React frontend to communicate with the backend through HTTP requests.

The API will handle:
- Creating expenses.
- Retrieving expenses.
- Updating expenses.
- Deleting expenses.
- Retrieving expense categories.
- Calculating spending analytics.
- Generating companion insights.

The API will use JSON to exchange data between the frontend and backend.

## 2. HTTP Methods

The API will use the following HTTP methods:

| Method | Purpose | Example |
|---|---|---|
| GET | Retrieve data | Get all expenses |
| POST | Create new data | Add an expense |
| PUT | Update existing data | Edit an expense |
| DELETE | Remove data | Delete an expense |

### Example

When the user adds a new expense, the frontend sends a POST request to the backend.

When the user opens their expense history, the frontend sends a GET request to retrieve their expenses.

## 3. Expense Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/expenses` | Create a new expense |
| GET | `/api/expenses` | Retrieve all expenses |
| GET | `/api/expenses/{id}` | Retrieve one expense by ID |
| PUT | `/api/expenses/{id}` | Update an existing expense |
| DELETE | `/api/expenses/{id}` | Delete an expense |

### Example: Create an Expense

Request:

POST `/api/expenses`

JSON body:

{
  "description": "Coffee",
  "amount": "8.50",
  "category_id": 1,
  "date": "2026-12-30"
}

## 4. Category Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/categories` | Retrieve all expense categories |
| POST | `/api/categories` | Create a new expense category |

### Example: Retrieve Categories

Request:

GET `/api/categories`

The backend returns a list of available categories in JSON format.

Example response:

[
  {
    "id": 1,
    "name": "Food"
  },
  {
    "id": 2,
    "name": "Transportation"
  },
  {
    "id": 3,
    "name": "Entertainment"
  }
]

## 5. Analytics Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/analytics/daily` | Retrieve daily spending summary |
| GET | `/api/analytics/weekly` | Retrieve weekly spending summary |
| GET | `/api/analytics/monthly` | Retrieve monthly spending summary |

### Analytics Response

The backend will return information such as:

- Total spending.
- Spending by category.
- Highest-spending category.
- Number of expenses.

The Analytics Service will calculate these values using the stored expense records.

## 6. Companion Insights Endpoint

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/companion/insights` | Retrieve a companion message or reaction based on spending activity |

### Example Response

{
  "message": "You spent $25 on Food today!",
  "mood": "happy"
}


