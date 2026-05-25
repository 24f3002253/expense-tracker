# Feature Spec: Monthly Budget Limit

## Goal
Allow users to set a monthly budget. The UI shows a progress bar
indicating how much of the budget has been used.

## Behaviour
- A number input at the top lets user set a budget (stored in localStorage)
- A progress bar fills up as total expenses approach the budget
- Bar turns red when expenses exceed 90% of the budget
- No backend changes needed — purely frontend

## Acceptance criteria
- Budget persists on page refresh (localStorage)
- Progress bar updates instantly when expenses are added/deleted
- Clear label showing "₹X spent of ₹Y budget"