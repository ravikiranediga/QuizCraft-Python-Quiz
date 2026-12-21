
from models import Deck, QuizSession
from storage import (
    load_decks,
    load_progress,
    save_progress,
    update_player_stats
)


def display_menu():
    print("\n" + "=" * 40)
    print("       QUIZCRAFT - MAIN MENU")
    print("=" * 40)
    print("1. Choose and play a deck")
    print("2. View my statistics")
    print("3. Quit")
    print("=" * 40)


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


def view_stats(progress, player_name):
    print("\n" + "=" * 40)
    print(f"       STATISTICS - {player_name}")
    print("=" * 40)

    print("Checking saved progress...")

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


def main():
    print("=" * 40)
    print("       WELCOME TO QUIZCRAFT")
    print("       Flashcard & Quiz Trainer")
    print("=" * 40)

    # Get player name
    player_name = input("\nEnter your name: ").strip()

    while not player_name:
        print("Name cannot be empty.")
        player_name = input("Enter your name: ").strip()

    # Load decks and progress
    deck_data = load_decks()
    progress = load_progress()

    if not deck_data:
        print("Unable to load question decks. Exiting.")
        return

    print(f"\nWelcome, {player_name}!")

    # Main menu loop
    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        print("\nDEBUG: Selected option =", repr(choice))

        # OPTION 1: PLAY QUIZ
        if choice == "1":

            deck = choose_deck(deck_data)

            if deck is None:
                continue

            if not deck.questions:
                print("This deck has no questions.")
                continue

            session = QuizSession(deck, player_name)

            result = session.run()

            # Update and save progress
            progress = update_player_stats(
                progress,
                player_name,
                result
            )

            save_progress(progress)

            print("\nYour progress has been saved!")

        # OPTION 2: VIEW STATISTICS
        elif choice == "2":

            print("\nDEBUG: Statistics option selected!")

            # Reload saved progress
            progress = load_progress()

            print("DEBUG: Progress data =", progress)
            print("DEBUG: Player name =", repr(player_name))

            view_stats(progress, player_name)

        # OPTION 3: QUIT
        elif choice == "3":

            print(f"\nGoodbye, {player_name}!")
            print("Thank you for using QuizCraft.")

            break

        # INVALID OPTION
        else:
            print("\nInvalid choice!")
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
