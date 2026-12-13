
import random


def load_questions(path):
    """Read questions and answers from a text file."""

    questions = []

    try:
        with open(path, "r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):

                line = line.strip()

                # Skip blank lines
                if not line:
                    continue

                # Check the question format
                if "|" not in line:
                    print(f"Warning: Invalid line {line_number}. Skipped.")
                    continue

                question, answer = line.split("|", 1)

                question = question.strip()
                answer = answer.strip()

                # Skip incomplete questions
                if not question or not answer:
                    print(f"Warning: Empty question or answer at line {line_number}.")
                    continue

                questions.append({
                    "question": question,
                    "answer": answer
                })

    except FileNotFoundError:
        print("Error: questions.txt file not found.")

    return questions


def ask_question(q):
    """Display a question and check the user's answer."""

    print("\n" + q["question"])

    user_answer = input("Your answer: ").strip().lower()

    correct_answer = q["answer"].strip().lower()

    if user_answer == correct_answer:
        print("Correct!")
        return True

    print("Incorrect!")
    return False


def play_quiz(questions):

    random.shuffle(questions)

    while True:

        try:
            total = int(input(
                f"\nHow many questions would you like? (1-{len(questions)}): "
            ))

            if 1 <= total <= len(questions):
                break

            print("Please enter a valid number.")

        except ValueError:
            print("Please enter a number.")

    selected_questions = questions[:total]

    score = 0
    wrong_answers = []

    for index, question in enumerate(selected_questions, start=1):

        print(f"\nQuestion {index}/{total}")

        if ask_question(question):
            score += 1
        else:
            wrong_answers.append(question)

    percentage = (score / total) * 100

    print("\n" + "=" * 35)
    print("          QUIZ RESULTS")
    print("=" * 35)

    print(f"Total Questions : {total}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {total - score}")
    print(f"Percentage      : {percentage:.2f}%")

    if wrong_answers:
        print("\nReview Incorrect Answers:")

        for item in wrong_answers:
            print(f"Question: {item['question']}")
            print(f"Correct Answer: {item['answer']}")
            print("-" * 30)

    print("=" * 35)


def main():

    print("=" * 35)
    print("       QUIZCRAFT")
    print("   Python Terminal Quiz")
    print("=" * 35)

    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions available.")
        return

    while True:

        play_quiz(questions)

        choice = input("\nPlay again? (y/n): ").strip().lower()

        if choice != "y":
            print("\nThank you for playing QuizCraft!")
            break


if __name__ == "__main__":
    main()
