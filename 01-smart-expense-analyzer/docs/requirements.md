# Kiah SmartSpend

## 1. Project Overview

Kiah SmartSpend is a personal expense-tracking web application designed to help users record, organize, and understand their spending habits. Unlike traditional expense trackers, Kiah SmartSpend combines financial tracking with a pixel-art, game-inspired experience to make managing expenses more enjoyable and interactive.

The application features an original illustrated companion character that reacts to the user's spending activity through different expressions and messages.

## 2. Project Goals

- Allow users to record and manage their daily expenses.
- Organize expenses into different spending categories.
- Display daily spending and the total amount spent.
- Help users understand their spending habits through summaries and insights.
- Introduce an interactive companion that responds to spending activity.
- Create an enjoyable experience through a pixel-art interface inspired by small games.
- Make expense tracking feel simple, engaging, and less like a chore.
## 3. Functional Requirements

### 3.1 Expense Management
- FR-01: Users can add an expense by entering its description, amount, category, and date.
- FR-02: Users can view their recorded expenses.
- FR-03: Users can edit an existing expense.
- FR-04: Users can delete an expense.

### 3.2 Expense Categorization
- FR-05: Users can manually assign a category to an expense.
- FR-06: The application can suggest a category based on the expense description.
- FR-07: Users can change an automatically suggested category.

### 3.3 Spending Analytics
- FR-08: Users can view their total daily spending.
- FR-09: Users can view weekly and monthly spending summaries.
- FR-10: Users can view how much they spend in each category.
- FR-11: The application can identify the user's highest-spending category.

### 3.4 Companion Interaction
- FR-12: The companion can react to the user's spending activity.
- FR-13: The companion can display different expressions and messages based on spending activity.
## 4. Non-Functional Requirements

### 4.1 Usability
- NFR-01: The application should have a simple and intuitive interface.
- NFR-02: The pixel-art design should make the experience enjoyable without making expense tracking confusing.
- NFR-03: Users should be able to add an expense quickly with minimal steps.

### 4.2 Performance
- NFR-04: The application should calculate spending summaries efficiently.
- NFR-05: The application should display expense information without noticeable delays under normal usage.

### 4.3 Accuracy
- NFR-06: Expense amounts and spending totals must be calculated accurately.
- NFR-07: The application should store and display expense dates and amounts correctly.

### 4.4 Reliability
- NFR-08: Saved expenses should remain available when the application is reopened.
- NFR-09: The application should handle invalid expense inputs without crashing.

### 4.5 Maintainability
- NFR-10: The application should have organized and modular code.
- NFR-11: Backend logic should be separated into appropriate modules.
## 5. User Stories

- US-01: As a user, I want to add expenses so I can keep track of my purchases.
- US-02: As a user, I want to view my expenses so I can understand where my money goes.
- US-03: As a user, I want to edit or delete expenses so I can correct mistakes.
- US-04: As a user, I want expenses to be categorized so I can organize my spending.
- US-05: As a user, I want category suggestions so I can save time when recording expenses.
- US-06: As a user, I want to view daily, weekly, and monthly summaries so I can understand my spending habits.
- US-07: As a user, I want to see my highest-spending category so I know where most of my money goes.
- US-08: As a user, I want the companion to react to my spending so the experience feels interactive and enjoyable.
- US-09: As a user, I want a pixel-art interface so managing expenses feels less like a chore.
## 6. Out of Scope (First Version)

The following features will not be included in the initial version of Kiah SmartSpend:

- Bank account integration.
- Automatic expense tracking from bank transactions.
- Multiple user accounts.
- AI-powered financial recommendations.
- Investment tracking.
- Advanced budgeting features.
- Mobile application (the initial version will be a web application).
