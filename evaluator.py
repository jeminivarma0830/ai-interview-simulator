import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')

def evaluate_answer(user, correct):
    user_words = set(word_tokenize(user.lower()))
    correct_words = set(word_tokenize(correct.lower()))

    match = user_words.intersection(correct_words)

    score = len(match) / len(correct_words)

    if score > 0.6:
        return "Excellent 🔥"
    elif score > 0.3:
        return "Average 👍"
    else:
        return "Poor ❌"