# 💸 Personal Expense Tracker

A Python-based console application for tracking personal expenses and managing budgets.  
The program reads expense and budget data from text files, allows users to add and view expenses, generates a visual bar chart, and checks for budget limits.

---

## 🚀 Features

- Add new expenses with date validation
- View all expenses
- View expenses grouped by category
- Search/filter expenses by category or description
- Generate a bar chart using Turtle graphics
- Budget alert system (warns if a category exceeds its budget)
- Persistent data storage using text files

---

## 🛠 Technologies Used

- Python 3
- datetime module
- turtle module
- File handling (.txt files)

---

## 📁 Required Files

Make sure these files exist in the same directory as the Python script:

### 1️⃣ expenses.txt

Format:
YYYY-MM-DD amount category description

Example:
2025-01-10 250 Food Grocery shopping  
2025-01-12 100 Transport Bus card  

---

### 2️⃣ budget.txt

Format:
Category budgetAmount

Example:
Food 1000  
Transport 500  
Entertainment 800  

---

## ▶️ How to Run

1. Install Python 3 if not already installed.
2. Place the following files in the same folder:
   - `expense-tracker.py`
   - `expenses.txt`
   - `budget.txt`
3. Open a terminal in that folder.
4. Run the program:

```bash
python expense-tracker.py
