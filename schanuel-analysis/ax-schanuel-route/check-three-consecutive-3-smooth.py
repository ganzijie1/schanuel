def is_three_smooth(value: int) -> bool:
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value == 1


solutions = [
    n
    for n in range(1, 1_000_000)
    if all(is_three_smooth(n + offset) for offset in (0, 1, 2))
]
assert solutions == [1, 2]

print("three-consecutive 3-smooth starts below 10^6:", solutions)
