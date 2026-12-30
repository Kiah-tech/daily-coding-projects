# Kiah SmartSpend - System Design

## 1. Technology Stack

| Component | Technology | Responsibility |
|---|---|---|
| Frontend | React + TypeScript | Build the interactive web application |
| Styling | Tailwind CSS | Style the pixel-art interface |
| Backend | Python + FastAPI | Handle application logic and API requests |
| ORM | SQLAlchemy | Connect Python to PostgreSQL |
| Database | PostgreSQL | Store expenses and categories |
| Migrations | Alembic | Manage database schema changes |
| Version Control | Git + GitHub | Track and manage project development |
## 2. High-Level Architecture

Kiah SmartSpend will use a three-layer architecture consisting of a frontend, backend, and database.

### Frontend
- Built with React and TypeScript.
- Displays the pixel-art interface.
- Allows users to add, edit, delete, and view expenses.
- Displays spending summaries and analytics.
- Displays the interactive companion and its reactions.

### Backend
- Built with Python and FastAPI.
- Handles requests from the frontend.
- Validates expense information.
- Manages expense and category operations.
- Calculates spending summaries.
- Handles the companion's rule-based reactions.

### Database
- Uses PostgreSQL to store application data.
- Stores expense records and categories.
- Maintains relationships between expenses and categories.

### Communication

The frontend communicates with the backend through HTTP requests using a REST API.

The backend uses SQLAlchemy to communicate with PostgreSQL and retrieve or store information.
## 3. Backend Components

The backend will be organized into separate modules, each responsible for a specific part of the application.

### 3.1 Expense Service
- Add new expenses.
- Retrieve existing expenses.
- Update expense information.
- Delete expenses.

### 3.2 Category Service
- Retrieve available expense categories.
- Allow expenses to be assigned to categories.
- Suggest categories based on expense descriptions.
- Allow users to change suggested categories.

### 3.3 Analytics Service
- Calculate daily spending totals.
- Calculate weekly and monthly spending totals.
- Calculate spending totals by category.
- Identify the highest-spending category.

### 3.4 Companion Service
- Generate responses based on spending activity.
- Display different expressions and messages.
- React to spending patterns using predefined rules.

The Companion Service will use information provided by the Analytics Service rather than calculating spending totals independently.
## 4. Frontend Components

The frontend will be built using React and TypeScript. It will provide a pixel-art, game-inspired interface that makes expense tracking enjoyable and interactive.

### 4.1 Dashboard
- Display the user's total spending.
- Display daily, weekly, and monthly spending summaries.
- Show the highest-spending category.
- Provide an overview of recent expenses.

### 4.2 Expense Form
- Allow users to enter an expense description.
- Allow users to enter an expense amount.
- Allow users to select a category.
- Allow users to select an expense date.
- Display automatic category suggestions.

### 4.3 Expense History
- Display previously recorded expenses.
- Allow users to edit expenses.
- Allow users to delete expenses.

### 4.4 Analytics
- Display spending totals by category.
- Display spending trends over time.
- Help users understand their spending habits.

### 4.5 Interactive Companion
- Display the user's original illustrated companion.
- Show different expressions and messages based on spending activity.
- Provide an interactive element that makes expense tracking more engaging.

### 4.6 Pixel-Art Interface
- Use a consistent pixel-art visual style.
- Include game-inspired visual elements and animations.
- Make the application visually engaging while keeping navigation simple.
## 5. Data Flow

The application follows a request-and-response flow between the frontend, backend, and database.

### 5.1 Adding an Expense

1. The user enters an expense through the React frontend.
2. The frontend sends an HTTP POST request to the FastAPI backend.
3. The backend validates the expense information.
4. The Expense Service processes the expense.
5. SQLAlchemy communicates with PostgreSQL to save the expense.
6. The backend returns a response to the frontend.
7. The dashboard updates to display the new expense.

### 5.2 Viewing Spending Analytics

1. The user opens the analytics section.
2. The frontend requests spending information from the backend.
3. The Analytics Service retrieves the relevant expenses.
4. The service calculates spending totals and category breakdowns.
5. The backend returns the calculated information.
6. The frontend displays the results using charts and summaries.

### 5.3 Companion Interaction

1. A user performs an expense-related action.
2. The application obtains the relevant spending information.
3. The Companion Service evaluates predefined rules.
4. The service generates an appropriate message or reaction.
5. The frontend displays the companion's updated expression or message.
## 6. Project Structure

The project will be organized into separate frontend and backend directories to keep the code modular and easy to maintain.

### Frontend
- `components/` - Reusable UI components.
- `pages/` - Application pages.
- `assets/` - Images, icons, and companion artwork.
- `styles/` - Styling and Tailwind CSS configuration.

### Backend
- `api/` - API endpoints.
- `services/` - Application logic and calculations.
- `models/` - Database models.
- `schemas/` - Request and response validation.
- `database/` - Database connection and configuration.

### Documentation
- `requirements.md` - Project requirements.
- `system-design.md` - Application architecture.
- `database-design.md` - Database structure.
- `api-design.md` - API endpoints.
- `algorithms.md` - Algorithms and logic.
