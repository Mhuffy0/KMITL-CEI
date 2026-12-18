print(" *** Kebab string ***")
raw = str(input("Enter some words: ")).lower()

words = raw.split()
kebab = "-".join(words)
print("Kebab-case =>", kebab)
print("===== End of program ======")