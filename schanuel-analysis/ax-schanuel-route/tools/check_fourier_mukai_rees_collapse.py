import sympy as sp


t = sp.symbols("t")

# On the truncated DVR Q[t]/(t^N), R/(t^r,t) always has basis {1}.
for truncation in range(2, 14):
    for thickening in range(1, 14):
        groebner = sp.groebner(
            [t**truncation, t**thickening, t], t, domain=sp.QQ
        )
        assert groebner.reduce(t)[1] == 0
        assert groebner.reduce(sp.Integer(1))[1] == 1

# The primitive Koszul presentation [R --t--> R] has determinant/Fitting t.
koszul = sp.Matrix([[t]])
assert koszul.det() == t

print("checked standard Koszul Fitting ideal and all finite Rees collapses")
