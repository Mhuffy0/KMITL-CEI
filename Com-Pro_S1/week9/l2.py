print(" *** Reverse Vowels ***")
raw = input("Enter a string : ")
vowels = "aeiouAEIOU"

temp = [c for c in raw if c in vowels]
result = "".join(temp.pop() if c in vowels else c
for c in raw)

print("Result :", result)
print("===== End of Program =====")