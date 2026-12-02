# import nltk
# from nltk.stem import PorterStemmer

# ps = PorterStemmer()

# with open("output2.txt", "r") as file:
#     lines = file.readlines()

# with open("output3.txt", "w") as outfile:

#     outfile.write("Original Word\tStemmed Word\n")

#     for line in lines:
#         word = line.strip()

#         if word and word not in ["WORDS:", "NUMBERS:", "SPECIAL CHARACTERS:"]:
#             if word.isalpha():
#                 stemmed = ps.stem(word)
#                 outfile.write(f"{word}\t{stemmed}\n")


#---------------------------------
# import nltk
from nltk.stem import WordNetLemmatizer

# nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

with open("output2.txt", "r") as file0:
    lines = file.readlines()

words = []

for line in lines[1:]:
    word = line.strip()

    if word == "NUMBERS:":
        break

    if  word.isalpha():
        words.append(word)

with open("output4.txt", "w") as outfile:

    outfile.write("Original Word\tLemmatized Word\n")

    for word in words:
        lemma = lemmatizer.lemmatize(word,pos = "n")
        outfile.write(f"{word}\t{lemma}\n")
