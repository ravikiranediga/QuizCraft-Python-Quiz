
from datetime import datetime


class Question:
    """Represents one quiz question."""

    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = str(answer).strip()
        self.choices = choices or []

    def check(self, user_answer):
        """Check a typed answer or multiple-choice answer."""

        user_answer = user_answer.strip()

        # Multiple-choice question
        if self.choices:
            return user_answer.upper() == self.answer.upper()

        # Typed-answer question
        return user_answer.lower() == self.answer.lower()


class Deck:
    """Represents a collection of quiz questions."""

    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                text=item["text"],
                answer=item["answer"],
                choices=item.get("choices")
            )
            for item in questions
        ]


class QuizSession:
    """Manages one quiz session."""

    def __init__(self, deck, player_name):
        self.deck = deck
        self.player_name = player_name

    def run(self):
        """Ask all questions and return the quiz result."""

        score = 0
        wrong_answers = []

        print(f"\nStarting {self.deck.name} quiz!")
        print(f"Player: {self.player_name}\n")

        for number, question in enumerate(
            self.deck.questions, start=1
        ):
            print(f"Question {number}: {question.text}")

            if question.choices:
                for index, choice in enumerate(
                    question.choices
                ):
                    letter = chr(65 + index)
                    print(f"{letter}) {choice}")

            user_answer = input("Your answer: ")

            if question.check(user_answer):
                print("Correct!\n")
                score += 1
            else:
                print("Incorrect!")
                wrong_answers.append({
                    "question": question.text,
                    "your_answer": user_answer,
                    "correct_answer": question.answer
                })
                print(f"Correct answer: {question.answer}\n")

        total = len(self.deck.questions)
        percentage = (score / total * 100) if total else 0

        result = {
            "player": self.player_name,
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "percentage": round(percentage, 2),
            "date": datetime.now().isoformat(),
            "wrong_answers": wrong_answers
        }

        print("=" * 35)
        print("QUIZ SUMMARY")
        print("=" * 35)
        print(f"Player: {self.player_name}")
        print(f"Deck: {self.deck.name}")
        print(f"Score: {score}/{total}")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Wrong answers: {len(wrong_answers)}")
        print("=" * 35)

        return result
