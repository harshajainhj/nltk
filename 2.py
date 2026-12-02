from nltk.corpus import wordnet as wn

prefixes = ('un', 'dis', 're')
suffixes = ('ing', 'ed', 'es', 's')

with open("output2.txt", "r") as file:
    lines = file.readlines()

words = []

for line in lines[1:]:
    word = line.strip()

    if word == "NUMBERS:":
        break

    if word.isalpha():
        words.append(word)

with open("morphology_output.txt", "w") as out:
    out.write("Word\tRoot\tPrefix\tSuffix\n")

    for word in words:
        root = word.lower()
        prefix = suffix = '-'

        for p in prefixes:
            if root.startswith(p) and wn.synsets(root[len(p):]):
                prefix = p
                root = root[len(p):]
                break

        for s in suffixes:
            if root.endswith(s):
                base = wn.morphy(root, 'v') or wn.morphy(root, 'n')
                if base and base != root:
                    suffix = s
                    root = base
                    break

        out.write(f"{word}\t{root}\t{prefix}\t{suffix}\n")
