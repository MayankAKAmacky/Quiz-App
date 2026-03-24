# Python Quiz App

A simple Python CLI project that asks a series of general knowledge questions and tracks the user's score.

## What this project does
This program runs a 5-question text-based quiz. It asks questions sequentially, accepts user input, and compares it against the correct answers. 

Features:
- Asks 5 general knowledge questions.
- Case-insensitive answer checking (e.g., "paris" and "Paris" both count as correct).
- Calculates and displays a final score out of 5.

## Concepts used
This project is part of my Month 1 Python learning roadmap and practices:
- Functions
- `for` loops
- Dictionaries (data storage)
- Dynamic string formatting (f-strings)
- Input handling and string methods (`.lower()`)
- Keeping score/state across a loop

## File
- `main.py` — main quiz script

## How to run
Open a terminal in this folder and run:

```bash
python main.py
```

## Example behavior
```text
welcome to quiz fuckers
What is the capital of France? : paris
Who wrote 'Romeo and Juliet'? : Shakespeare
...
your score is 5 out of 5
```

## Possible future improvements
- Restructure the data to use a single list of dictionaries instead of two separate dictionaries.
- Add different categories of questions.
- Pull questions from an external API or JSON file.
- Add a replay option at the end.

## Why I built this
This is a Python practice project for improving control flow (loops and conditionals) and basic user interaction via the command line.
