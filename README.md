# QuizCraft – Python Terminal Quiz Application

A beginner-friendly terminal-based quiz application developed using Python. QuizCraft allows users to select quiz decks, answer typed and multiple-choice questions, track their scores, and save individual player progress using JSON files.

## Project Overview

QuizCraft is a command-line quiz application designed to make learning Python and Data Structures more interactive.

The application supports multiple quiz decks, multiple-choice questions (MCQs), typed answers, score calculation, and persistent player statistics.

## Features

- **Multiple Quiz Decks:** Choose between Python and Data Structures (DSA) quizzes.
- **Typed Questions:** Enter answers directly through the terminal.
- **Multiple-Choice Questions:** Select answers using A, B, C, or D.
- **Score Calculation:** Displays total score, percentage, and incorrect answers.
- **Player Management:** Each player has separate saved statistics.
- **Progress Tracking:** Stores quiz attempts and best scores.
- **Persistent Storage:** Saves progress in `progress.json`.
- **Statistics Dashboard:** Displays attempts and best scores for each deck.
- **Automatic Progress File Creation:** Creates `progress.json` if it does not exist.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| JSON | Quiz questions and progress storage |
| OOP | Question, Deck, and QuizSession classes |
| File Handling | Reading and writing JSON files |
| VS Code | Development environment |
| PowerShell | Running the application |

## Project Structure

```text
QuizCraft/
│
├── main.py
├── models.py
├── storage.py
├── decks.json
├── progress.json
├── questions.txt
└── README.md
```

### File Description

| File | Description |
|---|---|
| `main.py` | Main menu, player input, deck selection, and application flow |
| `models.py` | Question, Deck, and QuizSession classes |
| `storage.py` | Loads decks, saves progress, and updates player statistics |
| `decks.json` | Contains quiz decks and questions |
| `progress.json` | Stores player attempts, scores, and history |
| `questions.txt` | Text-based question file from the Week 1 version |
| `README.md` | Project documentation |

## Object-Oriented Programming

### 1. Question Class

Represents an individual quiz question.

- Stores question text, correct answer, and optional choices.
- Uses the `check()` method to validate user answers.

### 2. Deck Class

Represents a collection of quiz questions.

- Creates Question objects from JSON data.
- Organizes questions under a deck name.

### 3. QuizSession Class

Manages one quiz session.

- Displays questions and answer options.
- Accepts user responses.
- Calculates scores and percentages.
- Returns quiz results after completion.

## How Progress Storage Works

QuizCraft uses JSON files to maintain quiz data.

- `decks.json` stores quiz questions.
- `progress.json` stores player statistics.
- Each player has separate records.
- Each deck tracks the number of attempts and the highest percentage score.

Example progress structure:

```json
{
    "Ravi": {
        "Python": {
            "attempts": 2,
            "best_score": 80.0,
            "history": []
        }
    }
}
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Visual Studio Code or another Python editor

### Step 1: Clone the Repository

```bash
git clone https://github.com/ravikiranediga/QuizCraft-Python-Quiz.git
```

### Step 2: Open the Project Folder

```bash
cd QuizCraft-Python-Quiz
```

### Step 3: Run the Application

```bash
python main.py
```

No external runtime libraries are required.

## Application Menu

```text
========================================
       QUIZCRAFT - MAIN MENU
========================================
1. Choose and play a deck
2. View my statistics
3. Quit
========================================
Enter your choice:
```

### How to Use

1. Start the application.
2. Enter your player name.
3. Select a quiz deck.
4. Answer typed or multiple-choice questions.
5. View your final score.
6. Select option 2 to view your statistics.
7. Restart the application to verify saved progress.

## Learning Outcomes

Through this project, I practised:

- Python object-oriented programming.
- Creating and using classes and methods.
- Modular programming using separate Python files.
- JSON data handling.
- File reading and writing.
- Input validation and conditional logic.
- Score calculation and progress tracking.
- Building an interactive terminal application.

## Internship

Developed as part of the **SkillMe Remote Python Internship – Week 1 and Week 2**.

## Author

**Ravi Kiran Ediga**

- GitHub: https://github.com/ravikiranediga
- LinkedIn: https://www.linkedin.com/in/ravikiranediga/

---

**Project:** QuizCraft – Python Terminal Quiz Application  
**Status:** Week 2 implementation completed and manually tested.