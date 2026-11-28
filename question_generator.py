
import nltk
import re

def generate_questions(text):
    sentences = nltk.sent_tokenize(text)
    questions = []

    for sentence in sentences:
        sentence = sentence.strip()

        if len(sentence.split()) < 5:
            continue

        if re.search(r"\bis\b", sentence, re.IGNORECASE):
            question = "What is " + sentence.split("is", 1)[-1].strip().rstrip(".") + "?"

        elif re.search(r"\bare\b", sentence, re.IGNORECASE):
            question = "What are " + sentence.split("are", 1)[-1].strip().rstrip(".") + "?"

        else:
            question = "Explain the following: " + sentence.rstrip(".") + "?"

        questions.append(question)

    return questions

