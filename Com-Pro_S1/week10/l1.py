def permut(str1, str2):
    if len(str1) == len(str2):
        char_counts = {}
        
        for char in str1:
            char_counts[char] = char_counts.get(char, 0) + 1
        
        for char in str2:
            if char not in char_counts:
                return False
            char_counts[char] -= 1
            if char_counts[char] < 0:
                return False
    else:
        return False        
    
    return True

print("*** Permutation ***")
a,b = str(input("Enter two strings: ")).split('/')

if permut(a,b) == True:
    print("String1 and String2 are permutation")
else:
    print("String1 and String2 are not permutation")
    
print("===== End of program =====")