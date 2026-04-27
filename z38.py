def build_numbers(digits_count, is_negative):
    digits = [] # список
    for digit in range(10):
        digits.extend([str(digit)] * digits_count[digit])

    if not is_negative:
        B = ''.join(sorted(digits, reverse=True))
        C_digits = digits_count.copy()
        first_digit = None
        for d in range(1, 10):
            if C_digits[d] > 0:
                first_digit = d
                C_digits[d] -= 1
                break

        if first_digit is None:  # все цифры нули
            C = '0'
        else:
            C = str(first_digit)
            # Остальные цифры по возрастанию
            for d in range(10):
                C += str(d) * C_digits[d]

    else:  # если отрицательное
        B_digits = digits_count.copy()
        first_digit = None
        for d in range(1, 10):
            if B_digits[d] > 0:
                first_digit = d
                B_digits[d] -= 1
                break

        if first_digit is None:  # все цифры нули
            B = '0'
        else:
            B = str(first_digit)
            # Остальные цифры по возрастанию
            for d in range(10):
                B += str(d) * B_digits[d]
        B = '-' + B
        C = '-' + ''.join(sorted(digits, reverse=True))

    return B, C

def main():
    with open('DIFFER.IN', 'r', encoding='utf-8') as fin:
        A_str = fin.read().strip()

    is_negative = A_str.startswith('-')
    digits_str = A_str.lstrip('-')
    digits_count = [0] * 10 #количество каждой цифры
    for ch in digits_str:
        if ch.isdigit():
            digits_count[int(ch)] += 1

    B_str, C_str = build_numbers(digits_count, is_negative)
    B = int(B_str)
    C = int(C_str)
    result = B - C

    with open('DIFFER.OUT', 'w', encoding='utf-8') as fout:
        fout.write(str(result))
main()