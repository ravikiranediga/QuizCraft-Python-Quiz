
import requests
import html
import random


API_URL = "https://opentdb.com/api.php"


def fetch_questions(amount, difficulty=None):
    """
    Fetch quiz questions from the Open Trivia Database API.

    Args:
        amount: Number of questions to fetch.
        difficulty: Optional difficulty (easy, medium, hard).

    Returns:
        A list of question dictionaries or an empty list on failure.
    """

    # Build API parameters
    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty.lower()

    try:
        print("\nConnecting to Open Trivia Database...")

        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        # Check API response code
        response_code = data.get("response_code")

        if response_code == 0:
            questions = []

            for item in data.get("results", []):

                # Decode HTML entities
                question_text = html.unescape(item["question"])
                correct_answer = html.unescape(item["correct_answer"])

                incorrect_answers = [
                    html.unescape(answer)
                    for answer in item["incorrect_answers"]
                ]

                # Combine correct and incorrect answers
                choices = incorrect_answers + [correct_answer]

                # Shuffle answer choices
                random.shuffle(choices)

                # Find correct answer letter
                correct_letter = chr(
                    65 + choices.index(correct_answer)
                )

                question = {
                    "text": question_text,
                    "answer": correct_letter,
                    "choices": choices,
                    "category": html.unescape(item["category"]),
                    "difficulty": item["difficulty"]
                }

                questions.append(question)

            return questions

        elif response_code == 1:
            print("No questions available for this selection.")

        elif response_code == 2:
            print("Invalid API parameters.")

        elif response_code == 3:
            print("Session token not found.")

        elif response_code == 4:
            print("API rate limit or question reset issue.")

        else:
            print("Unknown API response code:", response_code)

        return []

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Unable to connect. Check your internet connection.")

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)

    except (ValueError, KeyError, TypeError):
        print("Unexpected or invalid API response.")

    return []
