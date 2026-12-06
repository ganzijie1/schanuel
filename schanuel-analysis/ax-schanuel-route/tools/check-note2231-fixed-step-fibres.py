from itertools import product


def audit(q, e, pivot):
    z = len(e)
    assert e[pivot] > 0
    box = list(product(range(q), repeat=z))
    inside = 0
    for c in box:
        cp = tuple(c[i] + e[i] for i in range(z))
        if not all(0 <= cp[i] < q for i in range(z)):
            continue
        inside += 1
        j = c[pivot] // e[pivot]
        jp = cp[pivot] // e[pivot]
        star = tuple(c[i] - j * e[i] for i in range(z))
        starp = tuple(cp[i] - jp * e[i] for i in range(z))
        assert jp == j + 1
        assert starp == star
    lower = q**z - sum(abs(x) for x in e) * q ** (z - 1)
    assert inside >= max(0, lower)


for q in range(4, 12):
    audit(q, (1,), 0)
    audit(q, (2, -1), 0)
    audit(q, (-1, 2), 1)
    audit(q, (1, -2, 1), 0)

print("note2231 fixed-step label identity and boundary-density bound verified")
