from questions import data
import os
import random
import time


def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")


def header(text1, text2):
    print("=" * 70)
    print(text1.center(70))
    print(text2.center(70))
    print("=" * 70)


def question_quantity(diff_level):
    return {"Easy": 5, "Medium": 10, "Hard": 15}.get(diff_level, 5)


def all_subject_selection(diff_level):
    selected_questions = []
    for subject in ("Mathematics", "English", "Physics"):
        subject_questions = data.get(subject, {}).get(diff_level, [])
        selected_questions.extend(subject_questions)
    requested = question_quantity(diff_level)
    return random.sample(selected_questions, min(requested, len(selected_questions)))


def selected_questions(subject, diff_level):
    if subject == "All subjects":
        return all_subject_selection(diff_level)
    question_pool = data.get(subject, {}).get(diff_level, [])
    return random.sample(question_pool, min(question_quantity(diff_level), len(question_pool)))


def question_modifier(question):
    modified_question = question.copy()
    modified_question["options"] = question["options"][:]
    random.shuffle(modified_question["options"])
    return modified_question


def option_generator(options):
    labels = ["A", "B", "C", "D"]
    for label, option in zip(labels, options):
        print(f"{label}. {option}")


def get_answer(options):
    labels = ["A", "B", "C", "D"][:len(options)]
    while True:
        answer = input("Your answer: ").strip().upper()
        if answer in labels:
            return options[labels.index(answer)]
        print(f"Please choose from {', '.join(labels)}.")


def check_answer(user_answer, correct_answer):
    return user_answer == correct_answer


def play_one_question(question):
    modified_question = question_modifier(question)
    print(modified_question["question"])
    option_generator(modified_question["options"])
    result = check_answer(get_answer(modified_question["options"]), modified_question["answer"])
    print("\nCorrect!" if result else "Incorrect.")
    time.sleep(1)
    return result


def play_quiz(questions, subject):
    correct_answers = 0
    start_time = time.time()
    for index, question in enumerate(questions, start=1):
        clear_terminal()
        header(f"{subject} Quiz Game", f"Question {index} of {len(questions)}")
        print()
        if play_one_question(question):
            correct_answers += 1
    return correct_answers, round(time.time() - start_time, 2)


def time_converter(given_time):
    hours = int(given_time // 3600)
    minutes = int((given_time % 3600) // 60)
    seconds = round(given_time % 60, 2)
    return hours, minutes, seconds


def display_result(result):
    print("\n" + "=" * 40)
    print("QUIZ RESULTS".center(40))
    print("=" * 40)
    print(f"Player          : {result['user_name']}")
    print(f"Subject         : {result['subject']}")
    print(f"Difficulty      : {result['diff_level']}")
    print(f"Correct answers : {result['correct_answers']}")
    print(f"Wrong answers   : {result['wrong_answers']}")
    print(f"Total questions : {result['total_questions']}")
    print(f"Score           : {result['percentage']:.1f}%")
    print(f"Time taken      : {result['time_taken']}")
    print("=" * 40)
