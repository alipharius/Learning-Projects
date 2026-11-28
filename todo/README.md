# To-Do List (yet another one)

A small command-line to-do list written in Python. It's a warm-up project, made to practice moving from tutorials to building something small.

## What it does

- Add a task
- Show all tasks
- Mark a task as done (or back to pending)
- Delete a task
- Save tasks to `tasks.json` so they're still there next time

## How to run

You need Python 3 installed. No other packages are required.

```
python todo.py
```

Pick an option by typing its number, then follow the prompts.

## What I practiced

- Lists and dictionaries, then a small `Task` class
- Input validation with `try`/`except`
- Splitting code into small functions
- Saving and loading data with JSON

## Known limitations

- If `tasks.json` is corrupted, the program starts with an empty list, and the next save overwrites the broken file. There's no backup yet.
- Tasks only have a name and a status, with no dates or descriptions.
