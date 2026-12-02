import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

with open("sampletxt.txt", "r") as file:
    text = file.read()

with open("pos_output.txt", "w") as out:
    for sentence in sent_tokenize(text):
        tokens = word_tokenize(sentence)
        tags = nltk.pos_tag(tokens)

        for word, tag in tags:
            out.write(f"{word}\t{tag}\n")

        out.write("\n")