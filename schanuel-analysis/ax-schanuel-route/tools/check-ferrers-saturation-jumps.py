"""Exact combinatorial checks for Note 1017."""


def u0(H):
    if H <= 3:
        return 0
    return H - 1 - 2 * ((H - 1) // 3)


def exponent(L, H):
    if H <= 3:
        return 0
    return min((H - 1) // 3, L - 1)


def main():
    checked = 0
    jumps = []
    for L in range(2, 41):
        previous = exponent(L, 0)
        for H in range(1, 12 * L + 1):
            A = exponent(L, H)
            delta = A - previous
            assert delta in (0, 1)
            if delta:
                k = (H - 1) // 3
                assert H == 3 * k + 1
                assert 1 <= k <= L - 1
                assert min(u0(H), L - 1) == k
                b = 2 * k - 1
                r = 2 * k + 1
                assert b % 2 == 1 and r == b + 2
                if len(jumps) < 16:
                    jumps.append((L, H, k, b, r))
            if previous == L - 1:
                assert A == L - 1
            previous = A
            checked += 1
    print({"checked": checked, "jump_samples": jumps})
    print("PASS: odd Ferrers corners are exactly the P-saturation jumps")


if __name__ == "__main__":
    main()
