import json
import datetime
import matplotlib.pyplot as plt


class ExpenseTracker:
    def __init__(self, filename="expenses.json", budget=5000):
        self.filename = filename
        self.budget = budget
        self.tax_brackets = {"1": 0.05, "2": 0.12, "3": 0.18, "4": 0.28}
        self.expenses = self.load_data()

    def load_data(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.expenses, f, indent=4)

    def add_expense(self, category, amount, description, bracket_choice):
        rate = self.tax_brackets.get(bracket_choice, 0.18)
        tax = amount * rate
        total = amount + tax

        entry = {
            "date": datetime.date.today().strftime("%Y-%m-%d"),
            "category": category,
            "description": description,
            "total": round(total, 2)
        }

        self.expenses.append(entry)
        self.save_data()
        self.check_budget()

    def check_budget(self):
        current_total = sum(e['total'] for e in self.expenses)
        if current_total > self.budget:
            print(f"\n⚠️  BUDGET ALERT: You have exceeded your limit of {self.budget}!")
            print(f"Current Spending: {round(current_total, 2)}")

    def show_analysis(self):
        summary = {}
        for e in self.expenses:
            cat = e['category']
            summary[cat] = summary.get(cat, 0) + e['total']

        print("\n--- Category Breakdown ---")
        for cat, total in summary.items():
            print(f"{cat}: {total}")

        self.plot_data(summary)

    def plot_data(self, summary):
        if not summary: return
        labels = summary.keys()
        sizes = summary.values()
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.title("Spending Distribution")
        plt.show()


# --- Interface ---
tracker = ExpenseTracker(budget=2000)

while True:
    print("\n1. Add Expense | 2. Analysis & Chart | 3. Exit")
    cmd = input("Choice: ")

    if cmd == '1':
        cat = input("Category: ")
        desc = input("Desc: ")
        amt = float(input("Base Amount: "))
        print("Tax Brackets: 1(5%), 2(12%), 3(18%), 4(28%)")
        bracket = input("Select (1-4): ")
        tracker.add_expense(cat, amt, desc, bracket)
    elif cmd == '2':
        tracker.show_analysis()
    elif cmd == '3':
        break