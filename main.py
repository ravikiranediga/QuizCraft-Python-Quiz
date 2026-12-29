
from models import Deck, QuizSession
from api import fetch_questions

from storage import (
    load_decks,
    save_decks,
    load_progress,
    save_progress,
    update_player_stats
)


# ==========================================
# MAIN MENU
# ==========================================

def display_menu():
    print("\n" + "=" * 40)
    print("       QUIZCRAFT - MAIN MENU")
    print("=" * 40)
    print("1. Choose and play a deck")
    print("2. View my statistics")
    print("3. Play an online quiz")
    print("4. Quit")
    print("=" * 40)


# ==========================================
# CHOOSE OFFLINE DECK
# ==========================================

def choose_deck(deck_data):

    deck_names = list(deck_data.keys())

    if not deck_names:
        print("No question decks available.")
        return None

    print("\nAVAILABLE DECKS")
    print("-" * 40)

    for index, name in enumerate(deck_names, start=1):
        print(f"{index}. {name}")

    print("0. Back to main menu")

    choice = input("\nChoose a deck: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit():
        print("Please enter a valid number.")
        return None

    index = int(choice) - 1

    if index < 0 or index >= len(deck_names):
        print("Invalid deck selection.")
        return None

    deck_name = deck_names[index]

    return Deck(deck_name, deck_data[deck_name])


# ==========================================
# VIEW PLAYER STATISTICS
# ==========================================

def view_stats(progress, player_name):

    print("\n" + "=" * 40)
    print(f"       STATISTICS - {player_name}")
    print("=" * 40)

    player_stats = progress.get(player_name, {})

    if not player_stats:
        print("\nNo quiz attempts found for this player.")
        print("Please play a quiz first.")
        print("=" * 40)
        return

    print("\nYOUR QUIZ PERFORMANCE")

    for deck_name, stats in player_stats.items():

        attempts = stats.get("attempts", 0)
        best_score = stats.get("best_score", 0)

        print("\nDeck:", deck_name)
        print("Attempts:", attempts)
        print(f"Best score: {best_score:.2f}%")

    print("\n" + "=" * 40)


# ==========================================
# SAVE ONLINE QUESTIONS AS OFFLINE DECK
# ==========================================

def save_online_deck(questions):

    print("\n" + "=" * 40)
    print("       SAVE ONLINE QUESTIONS")
    print("=" * 40)

    deck_name = input(
        "Enter a name for your offline deck: "
    ).strip()

    if not deck_name:
        print("Deck name cannot be empty.")
        return

    deck_data = load_decks()

    if deck_name in deck_data:
        print("A deck with this name already exists.")
        print("Please choose another name.")
        return

    saved_questions = []

    for question in questions:

        saved_questions.append({
            "text": question["text"],
            "answer": question["answer"],
            "choices": question["choices"]
        })

    deck_data[deck_name] = saved_questions

    if save_decks(deck_data):

        print(f"\nOffline deck '{deck_name}' saved successfully!")
        print("You can play this deck without an internet connection.")


# ==========================================
# PLAY ONLINE QUIZ
# ==========================================

def play_online_quiz(player_name, progress):

    print("\n" + "=" * 40)
    print("          ONLINE QUIZ")
    print("=" * 40)

    # Select number of questions
    while True:

        amount = input(
            "How many questions? (5-10): "
        ).strip()

        if amount.isdigit() and 5 <= int(amount) <= 10:
            amount = int(amount)
            break

        print("Please enter a number between 5 and 10.")

    # Select difficulty
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Any difficulty")

    difficulty_choice = input(
        "Enter your choice: "
    ).strip()

    difficulty_options = {
        "1": "easy",
        "2": "medium",
        "3": "hard",
        "4": None
    }

    if difficulty_choice not in difficulty_options:
        print("Invalid choice. Using any difficulty.")
        difficulty = None
    else:
        difficulty = difficulty_options[difficulty_choice]

    # Fetch questions from API
    questions = fetch_questions(
        amount=amount,
        difficulty=difficulty
    )

    if not questions:

        print("\nUnable to start the online quiz.")
        print("Please check your internet connection.")
        print("You can still play your saved offline decks.")

        return progress

    print(f"\nSuccessfully fetched {len(questions)} questions!")

    # Ask to save questions for offline use
    save_choice = input(
        "\nSave these questions as an offline deck? (y/n): "
    ).strip().lower()

    if save_choice == "y":

        save_online_deck(questions)

    elif save_choice != "n":

        print("Invalid choice. Skipping deck save.")

    # Create online deck
    online_deck = Deck(
        "Online Quiz",
        questions
    )

    # Start quiz
    session = QuizSession(
        online_deck,
        player_name
    )

    result = session.run()

    # Save statistics
    progress = update_player_stats(
        progress,
        player_name,
        result
    )

    save_progress(progress)

    print("\nOnline quiz completed!")
    print("Your online quiz progress has been saved.")

    return progress


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    print("=" * 40)
    print("       WELCOME TO QUIZCRAFT")
    print("       Flashcard & Quiz Trainer")
    print("=" * 40)

    # Get player name
    player_name = input(
        "\nEnter your name: "
    ).strip()

    while not player_name:

        print("Name cannot be empty.")

        player_name = input(
            "Enter your name: "
        ).strip()

    # Load saved data
    deck_data = load_decks()
    progress = load_progress()

    if not deck_data:

        print("Unable to load question decks. Exiting.")
        return

    print(f"\nWelcome, {player_name}!")

    # Main menu loop
    while True:

        display_menu()

        choice = input(
            "Enter your choice: "
        ).strip()

        # OPTION 1: OFFLINE QUIZ
        if choice == "1":

            # Reload decks so newly saved decks appear
            deck_data = load_decks()

            deck = choose_deck(deck_data)

            if deck is None:
                continue

            if not deck.questions:

                print("This deck has no questions.")
                continue

            session = QuizSession(
                deck,
                player_name
            )

            result = session.run()

            progress = update_player_stats(
                progress,
                player_name,
                result
            )

            save_progress(progress)

            print("\nYour progress has been saved!")

        # OPTION 2: STATISTICS
        elif choice == "2":

            progress = load_progress()

            view_stats(
                progress,
                player_name
            )

        # OPTION 3: ONLINE QUIZ
        elif choice == "3":

            progress = play_online_quiz(
                player_name,
                progress
            )

        # OPTION 4: QUIT
        elif choice == "4":

            print(f"\nGoodbye, {player_name}!")
            print("Thank you for using QuizCraft.")

            break

        # INVALID OPTION
        else:

            print("\nInvalid choice!")
            print("Please enter 1, 2, 3 or 4.")


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
