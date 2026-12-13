# QuizCraft – Python Terminal Quiz Application

A simple, interactive command-line quiz application developed using Python. QuizCraft reads questions and answers from a text file, presents them in random order, evaluates user responses, and displays the final score with a review of incorrect answers.

## 🎯 Project Overview

QuizCraft is a beginner-friendly Python project developed as part of **Week 1 of my SkillMe Python Internship**.

The application provides a terminal-based quiz experience using questions stored in an external text file. It helps users practise Python interview questions while demonstrating fundamental programming concepts.

## ✨ Features

- **File Handling:** Loads questions and answers from `questions.txt`.
- **Randomized Questions:** Shuffles questions using Python's `random` module.
- **Flexible Quiz:** Allows users to choose the number of questions.
- **Answer Validation:** Accepts answers regardless of uppercase or lowercase letters and extra surrounding spaces.
- **Score Calculation:** Displays correct answers, incorrect answers, and final percentage.
- **Answer Review:** Shows incorrect questions along with their correct answers.
- **Play Again:** Allows users to restart the quiz without restarting the application.
- **Error Handling:** Skips blank and incorrectly formatted lines and handles missing files.

## 🛠️ Technologies Used

- Python 3
- Random Module
- File Handling
- Lists and Dictionaries
- Functions
- Loops and Conditional Statements
- Exception Handling

## 📁 Project Structure

```text
QuizCraft/
│
├── main.py
├── questions.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/QuizCraft-Python-Quiz.git
```

### 2. Navigate to the Project Folder

```bash
cd QuizCraft-Python-Quiz
```

### 3. Run the Application

```bash
python main.py
```

No external libraries are required. The project uses Python's built-in modules.

## 📝 Question File Format

Questions are stored in `questions.txt` using the following format:

```text
What is Python?|A programming language
Which keyword defines a function?|def
Which data type stores True or False?|bool
```

Each line contains a question and its answer separated by a pipe (`|`) symbol.

## 💻 Sample Output

```text
===================================
          QUIZCRAFT
      Python Terminal Quiz
===================================

How many questions would you like? (1-30): 3

Question 1/3
What is Python?
Your answer: A programming language
Correct!

Question 2/3
Which keyword defines a function?
Your answer: def
Correct!

Question 3/3
Which data type stores True or False?
Your answer: string
Incorrect!

===================================
             QUIZ RESULTS
===================================
Total Questions : 3
Correct Answers : 2
Wrong Answers   : 1
Percentage      : 66.67%
===================================
```

*Sample output is illustrative.*

## 📚 Concepts Practised

Through this project, I practised:

- Reading and parsing text files.
- Creating and using Python functions.
- Working with lists and dictionaries.
- Implementing `for` and `while` loops.
- Applying conditional statements.
- Validating and comparing user input.
- Handling errors and exceptions.
- Generating random question sequences.

## 🚀 Future Improvements

- Add multiple-choice questions (MCQs).
- Support multiple accepted answers.
- Add difficulty levels (Beginner, Intermediate, Advanced).
- Introduce a timer for each question.
- Store quiz history and previous scores.
- Add subject-wise question categories.

## 🎓 Internship Milestone

**Programme:** SkillMe Python Internship  
**Milestone:** Week 1 – Terminal Quiz from a Text File  
**Project:** QuizCraft – Python Terminal Quiz Application  
**Level:** Beginner

## 👨‍💻 Author

**Ravi Kiran Ediga**

- GitHub: https://github.com/ravikiranediga
- LinkedIn: https://linkedin.com/in/ravikiranediga/

---

*Built with Python as part of my journey towards becoming a Software and AI Engineer.*

#Python #PythonProjects #SkillMe #PythonInternship #QuizApplication