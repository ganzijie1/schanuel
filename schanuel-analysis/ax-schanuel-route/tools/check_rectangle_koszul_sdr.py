"""Verify the explicit integral SDR of the rectangle Koszul complex."""


def add(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            out[key] = out.get(key, 0) + value
            if out[key] == 0:
                del out[key]
    return out


def scale_shift(vector, di, dj, target_tag=None, sign=1):
    out = {}
    for (tag, i, j), value in vector.items():
        new_tag = tag if target_tag is None else target_tag
        out[(new_tag, i + di, j + dj)] = sign * value
    return out


def d1(vector, P, Q):
    out = {}
    for (tag, i, j), value in vector.items():
        if tag == "ea":
            term = {("c0", i + P, j): value}
        elif tag == "eb":
            term = {("c0", i, j + Q): value}
        else:
            raise AssertionError(tag)
        out = add(out, term)
    return out


def d2(vector, P, Q):
    out = {}
    for (tag, i, j), value in vector.items():
        assert tag == "eab"
        out = add(
            out,
            {("ea", i, j + Q): -value},
            {("eb", i + P, j): value},
        )
    return out


def h0(vector, P, Q):
    out = {}
    for (tag, i, j), value in vector.items():
        assert tag == "c0"
        if i >= P:
            out[("ea", i - P, j)] = value
        elif j >= Q:
            out[("eb", i, j - Q)] = value
    return out


def h1(vector, P, Q):
    out = {}
    for (tag, i, j), value in vector.items():
        if tag == "eb" and i >= P:
            out[("eab", i - P, j)] = value
        elif tag != "ea" and tag != "eb":
            raise AssertionError(tag)
    return out


def ip0(vector, P, Q):
    return {
        (tag, i, j): value
        for (tag, i, j), value in vector.items()
        if i < P and j < Q
    }


def check(P, Q):
    for i in range(0, 3 * P + 3):
        for j in range(0, 3 * Q + 3):
            c0 = {("c0", i, j): 1}
            assert d1(h0(c0, P, Q), P, Q) == add(c0, scale(ip0(c0, P, Q), -1))

            ea = {("ea", i, j): 1}
            assert add(h0(d1(ea, P, Q), P, Q), d2(h1(ea, P, Q), P, Q)) == ea

            eb = {("eb", i, j): 1}
            assert add(h0(d1(eb, P, Q), P, Q), d2(h1(eb, P, Q), P, Q)) == eb

            eab = {("eab", i, j): 1}
            assert h1(d2(eab, P, Q), P, Q) == eab

            # h^2=0 and h i=0.
            assert h1(h0(c0, P, Q), P, Q) == {}
            if i < P and j < Q:
                assert h0(c0, P, Q) == {}


def scale(vector, factor):
    return {key: factor * value for key, value in vector.items()}


if __name__ == "__main__":
    for P in range(1, 9):
        for Q in range(1, 9):
            check(P, Q)
    print("PASS: integral rectangle Koszul strong deformation retract")

