# Video 5: While Loops

To copy the code, click a file, then click the copy button at the top right of the code.

- [game_start.py](game_start.py): the game at the start of the video
- [game.py](game.py): the game at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `password.py` that keeps asking for the password until you type `python`.

## How the solution works

```python
password = input("Password: ")
while password != "python":
    print("Try again.")
    password = input("Password: ")
print("You are in!")
```

- The first `input` gets a password before the loop starts, so there's something to check.
- `while password != "python"` means keep going as long as the password is not equal to python.
- Inside the loop, it prints Try again and asks for a new password. Without that second `input`, the password would never change, and the loop would never stop.
- Once you type python, the loop ends, and the last line prints.
