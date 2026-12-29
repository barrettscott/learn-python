# Video 31: What's Next After Python Basics?

To copy the code, click a file, then click the copy button at the top right of the code.

- [try_it_solution.py](try_it_solution.py): the expense tracker with a way to delete an expense

**Try it:** Take the expense tracker from [video 29](../29-build-an-expense-tracker), and add something that you would really use. This solution adds a way to delete an expense.

## How the solution works

```python
def delete_expense(expenses):
    number = 1
    for expense in expenses:
        print(f"{number} {expense['item']}")
        number += 1
    choice = to_number(input("Delete which one? "))
    if choice >= 1 and choice <= len(expenses):
        expenses.pop(choice - 1)
    else:
        print("That number isn't on the list.")
```

- It prints each expense with a number, starting at 1, because that's how people count.
- `to_number` is from the guessing game. If you type a word, it gives you 0, and 0 isn't on the list.
- The list starts at index 0, so expense number 1 is at index 0. That's why it uses `choice - 1`.
- In the menu, it saves the list right after you delete something, so it's still gone the next time you run it.
