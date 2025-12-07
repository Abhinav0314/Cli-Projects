import sys

expenses = []

def add_expense():
    try:
        description = input('Please enter the description:')
        amount = float(input('Please enter the amount:'))
        category = input('Please enter the category(e.g., Food, Transport, Entertainment):').capitalize()
        expenses.append({'description': description, 'amount': amount,'category': category})
        print('Expense added successfully.')
    except ValueError:
        print('Please enter the valid Input.')

def view_expenses():
    if not expenses:
        print('No Expense recorded.')
        return
    print('\nExpenses:')
    formatted_expense = list(map(lambda e: f"{e['description']} (${e['amount']:.2f}) - {e['category']}", expenses))
    for idx, exp in enumerate(formatted_expense, start = 1):
        print(f'{idx}. {exp}')
    print(f"Total: ${sum(e['amount'] for e in expenses):.2f}")

def filter_expenses():
    if not expenses:
        print('No expenses to filter.')
        return
    print('\n Filter Options:')
    print('1. Filter by Amount')
    print('2. Filter by Category')
    choice = input('Please choose a filter option:')

    if  choice == '1':
        try:
            min_amount = float(input('Please enter a minimum amount:'))
            max_amount = float(input('Please enter a maximum amount:'))
            filtered = list(filter(lambda e: min_amount <= e['amount'] <= max_amount,expenses))
        except ValueError:
            print('Please enter valid number.')
            return
    elif choice == '2':
        category = input('Please enter the category to filter:').capitalize()
        filtered = list(filter(lambda e: e['category'] == category, expenses))
    else:
        print('Invalid choice.')
        return
    
    if not filtered:
        print('No expenses found matching the filter criteria.')
        return
    
    print('\nFiltered Expenses:')
    for e in filtered:
        print(f"{e['description']} ${e['amount']:.2f} - {e['category']}")
    print(f"Total: ${sum(e['amount'] for e in filtered):.2f}")

def update_expense():
    if not expenses:
        print('No expenses to update.')
        return
    view_expenses()
    try:
        index = int(input('Please enter the number of expense to update.')) - 1
        if 0 <= index <= len(expenses):
            print(f"Selected Expense : {expenses[index]}")
            description = input('Please enter the new description:')
            amount = input('Please enter the new amount:')
            category = input('Please enter the new category(e.g., Food, Transport, Entertainment):').capitalize()
            expenses[index] = {'description': description, 'amount': amount, 'category': category}
            print('Expense updated successfully.')
        else:
            print('Invalid Number.')
    except ValueError:
        print('Invalid input. Please enter a valid number.')

def delete_expense():
    if not expenses: 
        print('There are no expenses to delete')
        return
    view_expenses()
    try:
        index = int(input('Please enter the number of expense to delete.'))
        if 1 <= index <= len(expenses):
            removed = expenses.pop(index - 1)
            print(f"Removed : {removed['description']} (${removed['amount']:.2f})")
        else:
            print('Invalid Number.')
    except ValueError:
        print('Invalid input. Please enter a valid number.')

def category_insights():
    if not expenses:
        print('No expenses recorded to analyze.')
        return
    category_totals = {}
    total_expense = sum(e['amount'] for e in expenses)

    for expense in expenses:
        category = expense['category']
        category_totals[category] = category_totals.get(category, 0) + expense['amount']

        print('\nExpense Insights by Category:')

        for i, (category, amount) in enumerate(category_totals.items(), start=1):
            print(f"{i}. {category} (${amount:.2f}) - {category}")
        print(f"Overall Total: ${total_expense:.2f}")

def main():
    while True:
        print('\nExpense Tracker')
        print('1. Add Expense')
        print('2. View Expense')
        print('3. Filter Expenses')
        print('4. Update Expenses')
        print('5. Delete Expense')
        print('6. View Category Insights')
        print('7. Exit')
        choice = input('Please choose an option:')

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            filter_expenses()
        elif choice == '4':
            update_expense()
        elif choice == '5':
            delete_expense()
        elif choice == '6':
            category_insights()
        elif choice == '7':
            print('Exiting the program. Goodbye!')
            sys.exit()
        else:
            print('Invalid choice. Please select a valid option.')
if __name__ == '__main__':
    main()