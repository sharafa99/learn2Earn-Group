def calculate_percentage(correct_answers, total_questions):
    if total_questions == 0:
        return 0
    return round((correct_answers / total_questions) * 100, 2)


def build_result(correct_answers, total_questions, percentage, time_taken, user_config):
    hours, minutes, seconds = time_taken
    wrong_answers = total_questions - correct_answers
    duration = f"{hours}h {minutes}m {seconds}s"
    result = {
        "correct_answers": correct_answers,
        "wrong_answers": wrong_answers,
        "total_questions": total_questions,
        "percentage": percentage,
        "time_taken": duration
    }
    result.update(user_config)
    return result
