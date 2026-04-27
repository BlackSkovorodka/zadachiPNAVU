def sum_of_digits(num):
    total = 0
    n = abs(num)  # модуль числа , только полож числа
    while n > 0:
        total += n % 10
        n //= 10
    return total

def main():
    with open('SUMDIGIT.IN') as fin:
        data = fin.read().split()

    N = int(data[0])
    # Инициализация
    need_num = None
    need_sum = -1

    for i in range(1, N + 1):
        num = int(data[i])
        digit_sum = sum_of_digits(num)
        # Сравнение
        if digit_sum > need_sum or (digit_sum == need_sum and num > need_num):
            need_sum = digit_sum
            need_num = num

    with open('SUMDIGIT.OUT') as fout:
        fout.write(str(need_num))
main()