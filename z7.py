def main():
    N = int(input())

    if N <= 0 or N > 70:
        print(0)
        return

    point0, point1, point2 = 1, 1, 0  # для i = 1

    for i in range(2, N + 1):
        new0 = point0 + point1 + point2
        new1 = point0
        new2 = point1
        point0, point1, point2 = new0, new1, new2

    total = point0 + point1 + point2
    express = total - 1  # убираем стандартный маршрут
    print(express)

main()