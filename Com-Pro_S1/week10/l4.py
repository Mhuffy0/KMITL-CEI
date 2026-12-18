def triangleChecker(a,b,c):
    a, b, c = float(a), float(b), float(c)

    if a < 0 or b < 0 or c < 0:
        print("INPUTs cannot be negative.")
        return
    if a == 0 or b == 0 or c == 0:
        print("Side of triangle must not be zero.")
        return

    x, y, z = a, b, c
    if x > y:
        x, y = y, x
    if y > z:
        y, z = z, y
    if x > y:
        x, y = y, x

    diff = z*z - (x*x + y*y)

    if z >= x + y:
        print("==> NOT VALID sides.")
    elif a == b and b == c:
        print("==> Equilateral Triangle.")
    elif a == b or b == c or a == c:
        print("==> Isosceles Triangle.")
    elif -0.01 < diff < 0.01:
        print("==> Right Triangle.")
    else:
        print("==> Triangle.")

print(" *** Triangle Checker ***")
a,b,c = input("Enter side1 side2 side3 : ").split()
triangleChecker(a,b,c)
