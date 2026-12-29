# Video 21: String Methods

To copy the code, click a file, then click the copy button at the top right of the code.

You start this video with a new file called `expense.py`.

- [expense.py](expense.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `clean_email.py`. Clean up a messy email address, and then print the part after the @.

## How the solution works

```python
email = "  Maria@Example.COM "
email = email.strip().lower()
print(email)
print(email.split("@")[1])
```

- `strip` takes the spaces off both ends, and `lower` makes it all lowercase.
- You have to store the result, because string methods give you a new string.
- `split("@")` gives you a list with the two parts, and index 1 is the second one.
