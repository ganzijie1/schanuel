import sympy as s


alpha = s.sqrt(2)
lam = s.symbols("lambda", real=True, nonzero=True)

for m in range(-4, 5):
    for n in range(-4, 5):
        if (m, n) == (0, 0):
            continue
        gamma = s.expand(m + n * alpha)
        assert gamma != 0
        d1 = s.radsimp(1 / gamma)
        d2 = s.radsimp(alpha / gamma)
        assert not (d1.is_rational and d2.is_rational)
        assert s.simplify(d1 * gamma * lam - lam) == 0
        assert s.simplify(d2 * gamma * lam - alpha * lam) == 0

rules = [
    ({"real_algebraic_direction", "ace_theorem"}, "ace_character"),
    ({"ace_character"}, "real_positive_anchor"),
    ({"real_positive_anchor"}, "irrational_anchored_pair"),
    ({"irrational_anchored_pair", "real_anchored_theorem"}, "real_rai2"),
]

reached = {
    "real_algebraic_direction",
    "ace_theorem",
    "real_anchored_theorem",
}
while True:
    old = set(reached)
    for prerequisites, target in rules:
        if prerequisites <= reached:
            reached.add(target)
    if reached == old:
        break

assert "real_rai2" in reached
assert "complex_rai2" not in reached and "schanuel" not in reached
print("PASS: ACE plus the real anchored theorem reaches only real RAI2")
