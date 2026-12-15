import string

def word_counter():
    text = input("Enter a paragraph: ")

    #Count character

    characters=len(text)

    #text into lowecase then remove punctuation
    text = text.lower()
    cleaned_text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    #SPLIT PARA INTO WORDS THEN COUNT LENTH OF WORDS
    words= cleaned_text.split()
    total = len(words)

    #CALCULATE WORD FREQUENCY
    frequency_word = {}

    for word in words: 
        if word in frequency_word:
            frequency_word[word]+=1
        else:
            frequency_word[word]=1



# DISPLAY RESULT

    print("TOTAL WORDS:", total)
    print("TOTAL CHARACTERS:", characters )

    print("\n WORD FREQUENCY:\n",frequency_word)
    # for word,count in frequency_word.items():
    #     print(word,":",count)
        
    if frequency_word:
        most_used = max(frequency_word, key=frequency_word.get)
        print("Most used word: ",most_used)
    
word_counter()