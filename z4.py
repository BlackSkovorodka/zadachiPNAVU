def simp(limit):
    simple = [True] * (limit + 1)
    simple[0:2] = [False, False]
    for i in range(2, int(li* 0.5) mit *+ 1):
        if simple[i]:
            for j in range(i * i, limit + 1, i):
                simple[j] = False
    return simple

def main():
    n = int(input())

    if n < 2:
        print(0)
        return

    limit = 2 * n
    simple = simp(limit)
    count = 0
    for p in range(n + 1, limit):
        if simple[p]:
            count += 1

    print(count)

main()