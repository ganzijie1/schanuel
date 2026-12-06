#!/usr/bin/env python3
"""Check the all-s support/count identities of Note 1071."""


def audit(s):
    D = 2*s + 1
    B = s*s + 3*s + 1
    J = B + s
    d0 = 2*s*s + 10*s + 2
    K = s*(s + 4)
    assert J == K + 1
    assert d0 - D - 1 == 2*K
    labels = [(r, q) for r in range(1, 2*K + 1)
              for q in range((r + 1)//2, J)]
    assert len(labels) == K*J
    starts = {}
    for r, q in labels:
        starts.setdefault(r, q)
    for k in range(1, K + 1):
        assert starts[2*k - 1] == k
        assert starts[2*k] == k
    source_types = 2*((s + 3)*(s + 2)*(s + 1)//6)
    return {
        "s": s,
        "honest_source_dimension": B*source_types,
        "J": J,
        "paired_ferrers_depth": K,
        "intermediate_support_slots": len(labels),
        "obstruction_columns": 2*s,
    }


if __name__ == "__main__":
    for s in range(1, 21):
        print(audit(s))
    print("PASS: the intermediate band is the K by J paired Ferrers "
          "staircase of Note 1071")
