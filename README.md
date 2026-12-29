# QuizCraft – Python Terminal Quiz Application

A Python-based terminal quiz application that supports offline question decks and online quizzes using the Open Trivia Database API.

## Features

- **Offline Quiz:** Play saved question decks.
- **Online Quiz:** Fetch multiple-choice questions from Open Trivia Database.
- **Difficulty Selection:** Choose Easy, Medium, Hard, or Any.
- **Randomized Options:** Shuffle answer choices for every question.
- **HTML Entity Decoding:** Display readable questions and answers.
- **Player Statistics:** Track quiz attempts and best scores.
- **Offline Deck Saving:** Save online questions permanently in `decks.json`.
- **Error Handling:** Handle network errors, timeouts, and invalid API responses.
- **Persistent Progress:** Store player statistics in JSON.

## Technologies Used

- Python
- Requests
- REST API
- JSON
- Open Trivia Database API
- Object-Oriented Programming

## Project Structure

```text
QuizCraft/
│
├── main.py
├── models.py
├── storage.py
├── api.py
├── decks.json
├── progress.json
├── requirements.txt
├── README.md
└── .gitignore
```

`progress.json` is generated locally when the application saves player statistics. It is excluded from Git.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ravikiranediga/QuizCraft-Python-Quiz.git
```

2. Navigate to the project folder:

```bash
cd QuizCraft-Python-Quiz
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```powershell
.venv\Scripts\Activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

## Main Menu

1. Choose and play a deck
2. View my statistics
3. Play an online quiz
4. Quit

## Online API Integration

QuizCraft uses the Open Trivia Database API:

https://opentdb.com/api.php

The application sends HTTP GET requests with query parameters to retrieve multiple-choice questions.

It processes nested JSON responses, decodes HTML entities, shuffles answer options, and handles network errors and timeouts.

Online questions can also be saved as offline decks and reused without an internet connection.

## Learning Outcomes

- Working with REST APIs using Python Requests.
- Understanding HTTP requests and JSON responses.
- Processing nested JSON data.
- Handling exceptions and network failures.
- Using Python modules and Object-Oriented Programming.
- Persisting application data using JSON files.

## Author

**Ravi Kiran Ediga**

- GitHub: https://github.com/ravikiranediga
- LinkedIn: https://www.linkedin.com/in/ravikiranediga/
