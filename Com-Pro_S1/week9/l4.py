print(" *** String Rotation ***")
text, step = input("Enter string / step : ").rsplit("/", 1)
text = text.strip()
step = int(step)

n = len(text)
step = step % n if n else 0   # step >= n 0 stays 0

result = [text]
s = text
while True:                   # do-while: always rotate at least once
    s = s[step:] + s[:step]
    result.append(s)
    if s == text:
        break

rot_time = len(result) - 1
print("The rotation times =", rot_time)

w = len(str(rot_time))
lines = [f"{i:0{w}d} ==> {r}" for i, r in enumerate(result)]

if len(result) > 20:
    print("\n".join(lines[:5]))
    print(" . . . . .")
    print("\n".join(lines[-5:]))
else:
    print("\n".join(lines))
print("===== End of program =====")