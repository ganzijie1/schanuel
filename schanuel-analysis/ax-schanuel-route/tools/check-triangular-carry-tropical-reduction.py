#!/usr/bin/env python3
"""Floor-exponent audit for Note 1774's principal-symbol reduction."""


def E(s):
    return [[s*s//4, (s-1)*(s-1)//4],
            [(s+1)*(s+1)//4, s*s//4]]


def tropical_product(A, B):
    return [[min(A[i][0]+B[0][j], A[i][1]+B[1][j])
             for j in range(2)] for i in range(2)]


def check(limit=100):
    for s in range(1, limit+1):
        a = s*s//4
        c = (s+1)*(s+1)//4
        assert a+c == s*(s+1)//2
        d = c-a
        # Before primitive division Q has exponents
        # [[a+c,2a],[2c,a+c]], so its common exponent is 2a.
        Q = [[d, 0], [2*d, d]]
        raw = tropical_product(Q, E(s))
        target = E(s+1)
        for i in range(2):
            for j in range(2):
                gap = target[i][j]-raw[i][j]
                if s % 2 == 0 and (i,j) == (1,0):
                    assert gap == 1
                else:
                    assert gap == 0


if __name__ == "__main__":
    check()
    print("PASS: triangular determinant and primitive-Q valuations hold to depth 100")
    print("PARITY: only the even-step lower-left entry needs one forced cancellation")
    print("TARGET: identify its next symbol with the same adjacent Casoratian")
