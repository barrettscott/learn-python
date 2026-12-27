# Video 26: Save Data to a File

To copy the code, click a file, then click the copy button at the top right of the code.

- [tracker_start.py](tracker_start.py): the code at the start of the video
- [tracker.py](tracker.py): the code at the end of the video
- [try_it_solution.py](try_it_solution.py): the solution to the "try it" exercise

**Try it:** Make a file called `high_score.py` that saves a high score to a file, and then loads it back and prints it.

## How the solution works

```python
import json

high_score = 4
with open("high_score.json", "w") as file:
    json.dump(high_score, file)

with open("high_score.json") as file:
    saved = json.load(file)
print(saved)
```

- `"w"` opens the file for writing. If the file is not there, Python makes it.
- `json.dump` writes the value to the file.
- Without the `"w"`, `open` only reads, and `json.load` gives you the value back.
