# Video 29: 5 Python Problems

To copy the code, click a file, then click the copy button at the top right of the code.

- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Solve all five before you watch each solution.

## How the solution works

```python
def is_even(number):
    return number % 2 == 0

def bigger(a, b):
    if a > b:
        return a
    return b

def count_letter(word, letter):
    count = 0
    for character in word:
        if character == letter:
            count += 1
    return count

def reverse(word):
    result = ""
    for character in word:
        result = character + result
    return result

def first_repeat(numbers):
    seen = []
    for number in numbers:
        if number in seen:
            return number
        seen.append(number)
    return "No repeats"

print(is_even(10))
print(is_even(7))
print(bigger(12, 45))
print(count_letter("banana", "a"))
print(reverse("python"))
print(first_repeat([3, 8, 5, 8, 3]))
```

- `is_even`: `number % 2 == 0` is already True or False, so you can return it.
- `bigger`: if `a` is bigger, `return` ends the function right there. Otherwise it gets to `return b`.
- `count_letter`: the count starts at 0 and goes up each time the letter matches.
- `reverse`: each new letter goes in front of what you already have.
- `first_repeat`: keep a list of the numbers you have seen. The first one that is already in it is the answer.
