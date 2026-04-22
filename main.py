from questions import load_questions
from evaluator import evaluate_answer

questions = load_questions()

for q in questions:
    print("\nQuestion:", q["question"])
    user_answer = input("Your answer: ")

    score = evaluate_answer(user_answer, q["answer"])
    print("Score:", score)