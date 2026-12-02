import nltk
nltk.download('punkt')
from nltk.tokenize import word_tokenize

with open("sampletxt.txt", "r") as file:
    txt = file.read()

tokens = word_tokenize(txt)

with open("output1.txt", "w") as outfile:
    outfile.write("Token Number:\tToken\n")

    for i, x in enumerate(tokens, start=1):
        outfile.write(f"{i}\t\t{x}\n")

words = []
numbers = []
special_characters = []

with open("output1.txt", "r") as file:
    lines = file.readlines()

for line in lines[1:]:
    parts = line.split()

    if len(parts) >= 2:
        token = parts[-1]

        if token.isalpha():
            words.append(token)
        elif token.isdigit():
            numbers.append(token)
        else:
            special_characters.append(token)

with open("output2.txt", "w") as outfile:

    outfile.write("WORDS:\n")
    for x in words:
        outfile.write(x + "\n")

    outfile.write("\nNUMBERS:\n")
    for x in numbers:
        outfile.write(x + "\n")

    outfile.write("\nSPECIAL CHARACTERS:\n")
    for x in special_characters:
        outfile.write(x + "\n")





