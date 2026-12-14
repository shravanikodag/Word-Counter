import string

def word_counter():
    text = input("Enter a paragraph")

    #Count character
    characters=len(text)

    #text into lowecase then remove punctuation
    text = text.lower()
    cleaned_text = text.translate(
        str.maketrans("", "", string.punctuation)
    )