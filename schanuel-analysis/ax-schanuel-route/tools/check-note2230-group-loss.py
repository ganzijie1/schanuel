from fractions import Fraction


for n in range(1, 8):
    for m in range(0, 8):
        rows_exp = m + n
        collision_power = Fraction(n + 1, n)
        ordinary_groups_exp = m
        extra_groups_exp = m + 1

        ordinary = collision_power * rows_exp - Fraction(ordinary_groups_exp, n)
        extra = collision_power * rows_exp - Fraction(extra_groups_exp, n)

        assert ordinary == rows_exp + 1
        assert extra == rows_exp + 1 - Fraction(1, n)

print("note2230 extra conjugate index loses exactly H^(1/n) from the collision scale")
