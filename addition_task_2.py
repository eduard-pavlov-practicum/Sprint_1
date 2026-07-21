def digit_root(num):
    if 1<=num<=1e7 and isinstance(num, int):
        sum = 0
        if num<10:
            return num
        for ch in str(num):
            sum+=int(ch)
        if sum>9:
            sum = digit_root(sum)

        return sum
    else:
        print('число должно быть натуральным не больше 10 000 000')
        return -1

print(digit_root(12))
print(digit_root(1))
print(digit_root(1236107))

