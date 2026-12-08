import os
import time
import quiz_manager
import score_manager
import storage
from logo import quiz_logo


def header(text):
    print("=" * 70)
    print(text.center(70))
    print("=" * 70)


def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def choose_from_list(title, choices):
    clear_terminal()
    header(title)
    for index, value in enumerate(choices, start=1):
        print(f"{index}. {value}")
    while True:
        try:
            selected = int(input("\nChoose an option: "))
            if 1 <= selected <= len(choices):
                return choices[selected - 1]
        except ValueError:
            pass
        print(f"Enter a number from 1 to {len(choices)}.")


def get_name():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            return name
        print("Name cannot be empty.")


def user_config():
    name = get_name()
    subject = choose_from_list("SELECT SUBJECT", ["Mathematics", "English", "Physics", "All subjects"])
    difficulty = choose_from_list("SELECT DIFFICULTY", ["Easy", "Medium", "Hard"])
    return {"user_name": name, "subject": subject, "diff_level": difficulty}


def main():
    while True:
        clear_terminal()
        print(quiz_logo)
        print("1. Play Game\n2. View High Scores\n3. Exit")
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            player_config = user_config()
            selected = quiz_manager.selected_questions(
                player_config["subject"], player_config["diff_level"]
            )
            if not selected:
                print("No questions are available for that selection.")
                input("Press Enter to continue...")
                continue

            score, time_taken = quiz_manager.play_quiz(selected, player_config["subject"])
            duration = quiz_manager.time_converter(time_taken)
            percentage = score_manager.calculate_percentage(score, len(selected))
            result = score_manager.build_result(
                score, len(selected), percentage, duration, player_config
            )
            quiz_manager.display_result(result)
            storage.save_score(result, "scores.json")
            input("\nPress Enter to return to the menu...")

        elif choice == "2":
            clear_terminal()
            header("HIGH SCORES")
            scores = storage.load_scores("scores.json")
            if not scores:
                print("No scores recorded yet.")
            else:
                for index, result in enumerate(
                    sorted(scores, key=lambda item: item["percentage"], reverse=True)[:10],
                    start=1
                ):
                    print(f"{index}. {result['user_name']} — {result['subject']} "
                          f"({result['diff_level']}) — {result['percentage']:.1f}%")
            input("\nPress Enter to return to the menu...")

        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Please choose 1, 2 or 3.")
            time.sleep(1)


if __name__ == "__main__":
    main()
