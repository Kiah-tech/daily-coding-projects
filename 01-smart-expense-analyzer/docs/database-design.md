 Kiah SmartSpend - Database Design

## 1. Database Overview

Kiah SmartSpend will use PostgreSQL as its relational database.

The database will store expense records and expense categories. Each expense will be associated with a category so the application can organize spending and calculate summaries.

SQLAlchemy will be used to communicate with the database from the Python backend.
## 2. Database Tables

### 2.1 Category Table

Stores the categories used to organize expenses.

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | String | Category name |
| parent_id | Integer, Nullable | References another category for future subcategories |

### 2.2 Expense Table

Stores individual expenses recorded by the user.

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| description | String | Description of the expense |
| amount | Decimal | Expense amount |
| category_id | Integer | Foreign key referencing Category |
| date | Date | Date the expense occurred |
| created_at | DateTime | Date and time the record was created |
| updated_at | DateTime | Date and time the record was last updated |

## 3. Database Relationships

The database will have a one-to-many relationship between Category and Expense.

- One category can have many expenses.
- Each expense belongs to one category.
- The `category_id` column in the Expense table references the `id` column in the Category table.

### Example

A Food category can be associated with multiple expenses:

| Expense | Amount | Category |
|---|---:|---|
| Coffee | $8.50 | Food |
| Lunch | $15.00 | Food |
| Groceries | $42.00 | Food |

This relationship allows the application to group expenses by category and calculate spending totals.

## 4. Database Constraints

The database will use constraints to maintain data accuracy and consistency.

- **Primary Key:** Every expense and category must have a unique ID.
- **Foreign Key:** Every expense must reference an existing category.
- **NOT NULL:** Required fields such as description, amount, category_id, and date cannot be empty.
- **Positive Amount:** Expense amounts must be greater than zero.
- **Unique Category Name:** Category names should not be duplicated within the same parent category.

## 5. Database Usage for Analytics

The database will store individual expense records. The backend will retrieve these records to calculate spending summaries.

The application will use expense dates to calculate:

- Daily spending totals.
- Weekly spending totals.
- Monthly spending totals.
- Spending totals by category.
- The highest-spending category.

The Analytics Service will perform these calculations using Python dictionaries (hash maps).

The database will remain the source of truth. Analytics totals will be calculated from stored expense records rather than maintained in separate summary tables.


