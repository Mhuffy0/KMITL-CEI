def normal_sort(data):
    a = data[:]
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    return a


def sort_avoid_negative(data):
    a = data[:]
    pos = []
    for i in range(len(a)):
        if a[i] >= 0:
            pos.append(i)

    vals = normal_sort([a[i] for i in pos])
    for k in range(len(pos)):
        a[pos[k]] = vals[k]
    return a


print("*** Sort avoid negative number ***")
raw = input("Enter Input : ").split()
nums = [int(x) for x in raw]

print("Normal sort : ")
print(normal_sort(nums))
print("sort avoid negative number : ")
print(sort_avoid_negative(nums))
print("===== End of program =====")
