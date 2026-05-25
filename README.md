# Expense Tracker

A personal expense tracking web app built with Python (Flask) and HTML.

## How to run
1. Install Flask: `pip install flask`
2. Run: `python app.py`
3. Open: `http://127.0.0.1:5000`

## Features (base project)
- Add expenses with title, amount, category and date
- View all expenses in a table
- Delete any expense
- Data saved to a JSON file

---

## Branch: vibe_coded_submission

### What I did
I used Claude AI (vibe coding) to add a **category filter** feature.

### How I did it
I described what I wanted in plain English to Claude:
> "Add a dropdown to filter expenses by category in the table"

Claude generated the code and I pasted it into index.html.

### What changed
- Added a category filter dropdown above the expense table
- Only expenses matching the selected category are shown

---

## Branch: sdd_submission

### What I did
I used spec-driven development to add a **monthly budget tracker** feature.

### How I did it
1. First wrote a full spec in `SPEC.md` describing the feature
2. Then implemented it based on the spec

### What changed
- Added a budget input field (persists via localStorage)
- Added a progress bar showing how much of the budget is spent
- Bar turns red when expenses exceed 90% of budget

---

## Folder structure
```
expense-tracker/
├── app.py         # Flask backend
├── index.html     # Frontend UI
├── expenses.json  # Auto-created when you add expenses
├── SPEC.md        # Spec for the SDD feature
└── README.md      # This file
```