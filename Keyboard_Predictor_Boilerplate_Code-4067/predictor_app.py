import random
from collections import defaultdict, Counter
from pathlib import Path

BOOKS = {
    "alice": "books/alice.txt",
    "sherlock": "books/sherlock.txt"
}


def load_words(path):
    text = Path(__file__).parent.joinpath(path).read_text(
        encoding="utf-8"
    ).lower()

    words = []

    for word in text.split():
        word = "".join(c for c in word if c.isalpha())

        if word:
            words.append(word)

    return words


def train(words):
    model = defaultdict(Counter)

    for current, following in zip(words, words[1:]):
        model[current][following] += 1

    return model


def predict(model, word):
    suggestions = model.get(word.lower())

    if not suggestions:
        return []

    return suggestions.most_common(3)


def generate(model, start, length=10):
    words = start.lower().split()

    for __ in range(length):
        options = predict(model, words[-1])

        if not options:
            break

        choices = [word for word, count in options]
        weights = [count for word, count in options]

        next_word = random.choices(
            choices, weights=weights
        )[0]

        words.append(next_word)

    return " ".join(words)


if __name__ == "__main__":

    models = {}

    for author, path in BOOKS.items():
        words = load_words(path)
        models[author] = train(words)

        print(f"{author}: Learned {len(words)} words")

    author = input("\nChoose a book (alice/sherlock): ").lower()

    if author not in models:
        author = "alice"

    model = models[author]

    while True:
        word = input("\n Enter a word (or exit):").strip ()
        if word.lower() == "exit":
            break 
        suggestions = predict(model,word)

        if suggestions:
            print ("Suggestions:")
            for next_word, count in suggestions:
                print (f"{next_word}({count} times)")
        else:
            print ("No predictions found")
            print (generate(model, "alice was"))