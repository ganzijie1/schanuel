"""Exact coefficients of the global second-order spectral killer."""

import sympy as sp


X, Y, U, t = sp.symbols("X Y U t")


def killer(B):
    nodes = list(range(B + 1))
    etas = [sp.Integer(2) ** j for j in nodes]
    F = sp.prod(X - j for j in nodes)
    G = sp.prod(Y - eta for eta in etas)
    values = []
    for j, eta in zip(nodes, etas):
        fp = sp.diff(F, X).subs(X, j)
        gp = sp.diff(G, Y).subs(Y, eta)
        values.append((j, sp.cancel(eta * gp / fp)))
    C0 = sp.interpolate(values, X)
    lam = sp.Integer(0)
    while True:
        C = sp.expand(C0 + lam * F)
        trial = []
        for j in nodes:
            trial.append(
                sp.factor(
                    -sp.diff(C, X).subs(X, j) * sp.diff(F, X).subs(X, j)
                    - C.subs(X, j) * sp.diff(F, X, 2).subs(X, j) / 2
                )
            )
        if all(value != 0 for value in trial):
            break
        lam += 1
    e_values = []
    for j, eta in zip(nodes, etas):
        fp = sp.diff(F, X).subs(X, j)
        gp = sp.diff(G, Y).subs(Y, eta)
        gpp = sp.diff(G, Y, 2).subs(Y, eta)
        e_values.append((eta, -sp.cancel((eta**2 * gpp + eta * gp) / (2 * fp**2))))
    E = sp.interpolate(e_values, Y)
    leading = []
    for j, eta in zip(nodes, etas):
        # In G(eta*exp(Ut)) the t^2 coefficient is divisible by U^2.
        # Hence the coefficient of U*t^2 in R is the negative t^2
        # coefficient of C(j+t)F(j+t).
        rho00 = -(
            sp.diff(C, X).subs(X, j) * sp.diff(F, X).subs(X, j)
            + C.subs(X, j) * sp.diff(F, X, 2).subs(X, j) / 2
        )
        leading.append(sp.factor(rho00))
    return sp.factor(F), sp.factor(G), sp.factor(C), sp.factor(E), leading


if __name__ == "__main__":
    for B in range(1, 11):
        F, G, C, E, leading = killer(B)
        print({"B": B, "C": C, "E": E, "rho_j(0,0)": leading}, flush=True)
