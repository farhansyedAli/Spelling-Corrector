from textblob import TextBlob


def correct_text(t: str):
    c = TextBlob(t)
    return c.correct()


print(correct_text(input("Enter the word:")))