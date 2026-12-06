#!/usr/bin/env python3
"""Check q=i+j+epsilon-a for source-symbol monomials."""


def audit(limit: int = 10):
    checked = 0
    for a in range(limit+1):
        for r in range(limit+1):
            for extra in range(limit+1):
                J = a+r+extra
                epsilon = J % 2
                j = J//2
                for ell in range(limit+1):
                    d = J+2*ell
                    i = d//2
                    q_direct = J+ell-a
                    q_parity = i+j+epsilon-a
                    assert d == 2*i+epsilon
                    assert q_direct == q_parity
                    checked += 1
    return checked


if __name__ == "__main__":
    checked = audit()
    print({"identities_checked": checked})
    print("PASS: the parity projection gives q=i+j+epsilon-a")
