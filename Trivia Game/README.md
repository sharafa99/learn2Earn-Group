# Trivia Game

A Python command-line quiz game with subject and difficulty selection, shuffled multiple-choice options, timed sessions and locally stored high scores.

## Features

- Choose Mathematics, English, Physics or all subjects
- Choose Easy, Medium or Hard difficulty
- Randomise question order and answer-option order
- Calculate correct answers, incorrect answers and percentage score
- Track time taken
- Save and display the top ten scores

## Requirements

- Python 3.9 or later
- The question bank in `questions.py`
- No third-party packages required

## Run

```bash
python main.py
```

## Question bank

The application expects `questions.py` to expose a dictionary named `data`, organised by subject and difficulty. Each question must contain `question`, `options` and `answer` keys. Keep your complete question bank in this file.

The application selects up to 5 Easy, 10 Medium or 15 Hard questions, depending on how many questions are available in the selected pool.

## Project structure

- `main.py` — menu and game flow
- `questions.py` — question bank (your existing file)
- `quiz_manager.py` — question selection, quiz flow and display
- `score_manager.py` — score calculations and result construction
- `storage.py` — high-score JSON storage
- `logo.py` — terminal title art

Generated `scores.json` is excluded from Git.
