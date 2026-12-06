"""A bordered determinant selects the high slope only after a deep congruence."""


def vp(n, p):
    if n == 0:
        return 10**9
    value = 0
    while n % p == 0:
        value += 1
        n //= p
    return value


p = 7
for a, b in [(1, 3), (2, 5), (3, 7)]:
    # r=(p^a,2p^b), h=(1,h2): the leading high-slope units do not cancel.
    for depth in range(0, b - a + 2):
        h2 = p**depth
        determinant = 2 * p**b - h2 * p**a
        expected = b if depth >= b - a else a + depth
        assert vp(determinant, p) == expected

print("bordered determinant reaches the high slope exactly at depth b-a: passed")
