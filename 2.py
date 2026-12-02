from nltk.corpus import wordnet as wn

# import nltk
# nltk.download('wordnet')

prefixes = ('un', 'dis', 're')
suffixes = ('ing', 'ed', 'es', 's')

with open('output2.txt', 'r') as file, open('morphology_output.txt', 'w') as out:
    out.write('Word\tRoot\tPrefix\tSuffix\n')
    reading = False

    for line in file:
        word = line.strip()

        if word == 'WORDS:':
            reading = True
            continue
        if word == 'NUMBERS:':
            break
        if not reading or not word:
            continue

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

        out.write(f'{word}\t{root}\t{prefix}\t{suffix}\n')

print('Results saved to morphology_output.txt')


# The program performs basic rule-based morphological analysis using WordNet to find possible base forms of words. The prefixes (`un`, `dis`, `re`) and suffixes (`ing`, `ed`, `es`, `s`) are **hardcoded**, meaning the program checks only these predefined affixes; it does not discover prefixes and suffixes automatically. WordNet's `morphy()` function helps identify a possible base form, but it does not identify affix boundaries. Therefore, the program may miss affixes not included in the rules or incorrectly split words such as `discover` into `dis + cover`. It also cannot fully analyse irregular forms such as `went → go` through affix removal. Hence, the program demonstrates simple morphological analysis, but its accuracy and coverage are limited by the manually defined rules.