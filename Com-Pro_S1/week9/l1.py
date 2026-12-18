print(" *** Adding number ***")
raw = str(input("Enter your words : "))

words = raw.split()
count = 1
for i in words:
    #odd
    if count % 2 != 0:
        i = i + str(count)
        
    else :
        i = i[::-1] + str(count)
        
    count+= 1
        
    print(i, end=" ")
print("\n==== End of program =====")