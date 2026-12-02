from nltk.stem import PorterStemmer, WordNetLemmatizer

ps = PorterStemmer()
lemmatizer = WordNetLemmatizer()

with open("output2.txt", "r") as file:
    lines = file.readlines()

words = []

for line in lines[1:]:
    word = line.strip()

    if word == "NUMBERS:":
        break

    if word.isalpha():
        words.append(word)

# Stemming
with open("output3.txt", "w") as outfile:
    outfile.write("Original Word\tStemmed Word\n")

    for word in words:
        stemmed = ps.stem(word)
        outfile.write(f"{word}\t{stemmed}\n")

# Lemmatization
with open("output4.txt", "w") as outfile:
    outfile.write("Original Word\tLemmatized Word\n")

    for word in words:
        lemma = lemmatizer.lemmatize(word, pos="n")
        outfile.write(f"{word}\t{lemma}\n")
