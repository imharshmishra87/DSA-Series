def return_sum(a: int, b: int) -> int:
    def count_ones(num):
        count = 0
        while num > 0:
            num &= num - 1
            count += 1
        return count

    s1 = count_ones(a)
    s2 = count_ones(b)
    if s1 >= s2:
        return s1 * s2
    return s2 / s1


print(return_sum(s1=14, s2=6))
