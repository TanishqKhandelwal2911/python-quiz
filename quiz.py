import random

def load_questions_from_file(filename):
    questions = []
    with open(filename, "r") as file:
        blocks = file.read().strip().split("\n\n")

        for block in blocks:
            lines = block.strip().split("\n")
            q = {
                "question": lines[0],
                "options": lines[1:5],
                "answer": lines[5].strip()
            }
            questions.append(q)
    return questions

def ask_question(q):
    print("\n" + q["question"])
    for opt in q["options"]:
        print(opt)

    user_answer = input("Enter your answer (A/B/C/D): ").upper().strip()

    if user_answer == q["answer"]:
        print("Correct!")
        return True
    else:
        print("Wrong! Correct answer was:", q["answer"])
        return False

def start_quiz():
    print("\n==== Welcome to the Python Quiz Game ====")
    print("You will be asked 15 questions.\n")

    questions = load_questions_from_file("questions.txt")
    random.shuffle(questions)

    score = 0
    total = len(questions)

    for q in questions:
        if ask_question(q):
            score += 1

    print("\n=== Quiz Completed! ===")
    print(f"Your Final Score: {score}/{total}")

start_quiz()
