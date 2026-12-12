
"""Quiz Application - displays MCQs, accepts answers, calculates score
and displays the final result."""

QUESTIONS = [
    {"question": "Which command creates a new Git repository?",
     "options": ["git start", "git init", "git new", "git create"],
     "answer": 2},
    {"question": "Which command saves staged changes to the repository history?",
     "options": ["git push", "git add", "git commit", "git pull"],
     "answer": 3},
    {"question": "Which command uploads local commits to a remote repository?",
     "options": ["git push", "git fetch", "git clone", "git merge"],
     "answer": 1},
    {"question": "Which command creates and switches to a new branch?",
     "options": ["git branch -d", "git checkout -b", "git switch -r", "git merge -b"],
     "answer": 2},
    {"question": "Which command shows the commit history?",
     "options": ["git status", "git diff", "git log", "git show-all"],
     "answer": 3},
]


def get_answer(num_options):
    """Keep asking until the user enters a valid option number."""
    while True:
        choice = input("Enter your answer (1-{}): ".format(num_options)).strip()
        if choice.isdigit() and 1 <= int(choice) <= num_options:
            return int(choice)
        print("Invalid input. Please enter a number between 1 and {}.".format(num_options))


def ask_question(number, item):
    """Display one question and return True if answered correctly."""
    print("\nQ{}. {}".format(number, item["question"]))
    for i, option in enumerate(item["options"], start=1):
        print("   {}. {}".format(i, option))
    if get_answer(len(item["options"])) == item["answer"]:
        print("Correct!")
        return True
    print("Wrong! Correct answer: {}. {}".format(
        item["answer"], item["options"][item["answer"] - 1]))
    return False


def show_result(score, total):
    percentage = score * 100 / total
    print("\n" + "=" * 34)
    print("            FINAL RESULT")
    print("=" * 34)
    print("Total questions : {}".format(total))
    print("Correct answers : {}".format(score))
    print("Wrong answers   : {}".format(total - score))
    print("Score           : {}/{}".format(score, total))
    print("Percentage      : {:.1f}%".format(percentage))
    if percentage >= 80:
        print("Grade           : Excellent")
    elif percentage >= 50:
        print("Grade           : Good")
    else:
        print("Grade           : Needs improvement")


def main():
    print("=" * 34)
    print("     MULTIPLE CHOICE QUIZ")
    print("=" * 34)
    score = 0
    for number, item in enumerate(QUESTIONS, start=1):
        if ask_question(number, item):
            score += 1
    show_result(score, len(QUESTIONS))


if __name__ == "__main__":
    main()
