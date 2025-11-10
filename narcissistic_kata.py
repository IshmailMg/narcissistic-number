def narcissistic(value):
    #Changed the value to string so that can loop through the value arg
    num = str(value)
    value_len = len(num)
    square_sum = 0

    for number in num:
        square_sum += int(number) ** value_len

    return square_sum == value