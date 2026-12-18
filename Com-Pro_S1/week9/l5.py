print(" *** String Mountains ***")
words = input("Enter strings : ").split()

height = 0
for w in words:
    n = len(w)
    if n > height:
        height = n
        
for h in range(height, 0, -1):
    parts = []
    for w in words:
        n = len(w)
        if h > n:
            row = "-" * (2 * n - 1)
        elif h == 1:
            row = w + w[::-1][1:]
        elif h == n:
            row = "-" * (n - 1) + w[-1] + "-" * (n - 1)
        else:
            gap = 2 * n - 1 - 2 * h
            row = "-" * (h - 1) + w[h - 1] + "." * gap + w[h - 1] + "-" * (h - 1)
        parts.append(row)
    print(f"{h:02d} | " + " | ".join(parts) + " |")
print("===== End of program =====")
