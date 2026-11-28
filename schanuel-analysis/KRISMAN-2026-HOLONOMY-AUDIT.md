# Audit of the 2026 log-product holonomy preprint

## 1. Status and exact claim

The preprint *Products of two logarithms and arithmetic holonomy bounds*
(Hexagon 2611.00703v1, indexed as aiXiv:2611.02270, 20 November 2026) is a
useful research lead, but it is not an unconditional established theorem. It
is explicitly conditional on Theorem 7.0.1 of the Calegari--Dimitrov--Tang
preprint, and its hosting record labels it AI-derived. The local source and
certificate repository were inspected at

```text
literature/log-products-irrationality/
```

Its stated four-term result is

```text
1, log(1+1/q), log(1-1/q),
log(1+1/q) log(1-1/q)
```

linearly independent over `Q` for `q >= 26`; the new holonomy computation
covers `26 <= q <= 53`, while Hata covers `q >= 54`. Version 2 of the local
source also contains a degree-eight non-univalent map proving irrationality of
the product for `22 <= q <= 25`. That extension is weaker than the four-term
statement unless further irreducibility certificates are supplied.

## 2. Auditable requirements matrix

| Requirement from the paper | Required input | Local evidence | Status |
|---|---|---|---|
| CDT arithmetic holonomy inequality | CDT Theorem 7.0.1 | `literature/cdt-source/L2chi.tex`; quoted in `main.tex` | conditional |
| Lysov forms and denominator type | explicit `Q_n`, contact and denominator identities | `code/thm1_cor2/`; exact scripts and filed outputs | implemented in source |
| Fourteen independent holonomic functions | order-13 minimal operator plus constant | exact recurrence and Arb monodromy/rank certificates | certified only at listed `q` |
| Admissible degree-eight map | even ramification over `y_2,y_3`, no interior poles | Section `sec:nonuniv`, `cert_map.py` | certified for `22 <= q <= 25` |
| Positive holonomy margin | `M_phi=L_phi-T(phi)/14-tau>0` | filed Arb certificates | verified for `22 <= q <= 25` |
| Extension to `q=2,3` | a new admissible map or smaller denominator rate | no certificate or theorem in the paper | not started by paper |
| Implication for dimension-two Schanuel | exclude every polynomial relation in two logarithms | four-term linear independence only | absent |

This matrix prevents the paper's computer-assisted range statement from being
silently upgraded either to an unconditional theorem or to algebraic
independence.

## 3. Exact analytic budget

For the Lysov module the number of functions is `m=14` and

```text
tau = 6 * 195/196 = 5.9693877551020408...
M_phi = L_phi - T(phi)/14 - tau,
L_phi = log|phi'(0)|.
```

For a univalent map, `T(phi)=L_phi`. The Koebe budget is therefore

```text
M_14(q) = (13/14) log(4 y_2) - tau.
```

The degree-eight map branches over the two middle reflection singularities.
Its certified values reach `q=22`; at `q=21` its true numerical margin is about
`-0.0023`, not merely a loose interval bound. The paper notes that branching
over `y_1,y_4` gives larger admissible domains, but does not compute their
budgets.

There is a useful necessary condition independent of the overflow:

```text
T(phi) >= L_phi   (for the paper's map, with a unique zero at 0),
M_phi > 0  =>  L_phi > 14*tau/13 = 6.428571428571...,
|phi'(0)| > 619.288617759...
```

Thus the missing small-`q` range is not a perturbative continuation of the
`q=21` computation.

## 4. Reproduced small-q diagnostic

The filed floating prototype `proto_map.py` was run without changing the map.
These values are diagnostics, not interval certificates:

| `q` | `L_phi` | `T(phi)-L_phi` | `M_phi` |
|---:|---:|---:|---:|
| 2 | 1.1440048557 | 1.5824504195 | -5.0201297048 |
| 3 | 2.2722941692 | 1.4834595255 | -3.9653617069 |
| 20 | 6.4188072447 | 1.2076833715 | -0.0953298401 |
| 21 | 6.5185408228 | 1.2023029375 | -0.0023357724 |

For comparison, the four reflection points are approximately

```text
q=2:  1.3480e-6, 0.3017846, 2.5110376, 14.9371765
q=3:  9.6785e-8, 1.0724410, 4.2033166, 34.9742423.
```

The full reflection orbifold is the sphere with four order-two cone points and
the point at infinity removed. Its orbifold Euler characteristic is negative;
equivalently, the double cover is a genus-one curve with two punctures. Hence
its universal cover is the disc, not the plane. Adding the two missing branch
points gives a finite extremal conformal-radius problem; it does not make
`|phi'(0)|` arbitrarily large for free. Moreover the holonomy functional
`T(phi)` charges non-univalence, so conformal radius alone is not the target
functional.

## 5. Why even a small-q success would not prove Schanuel

Write `x=log 2`, `y=log 3`. At the two tempting parameters the product terms
become

```text
q=2: log(3/2) log(1/2) = x^2-xy,
q=3: log(4/3) log(2/3) = 2x^2-3xy+y^2.
```

Four-term linear independence at either parameter would only control one
quadratic form together with `1` and two linear forms. Even both statements
together do not exclude an arbitrary algebraic relation `P(x,y)=0`, and do not
by themselves prove that `xy` is transcendental. The exact target retained in
`DIMENSION-TWO-ESSENTIAL-CORE.md` is an all-degree isolated-intersection lower
bound, not a finite list of quadratic irrationality statements.

## 6. Productive next use of this route

There are two honest research targets:

1. Compute or rigorously bound the optimal value of
   `L_phi-T(phi)/14` on the four-reflection orbifold for `q=2,3`. A value at
   most `tau` would close this entire Lysov-module escape route.
2. Reduce the denominator rate below `tau`, or build symmetric-power modules
   whose analytic budget grows faster than their denominator rate. This is
   the only version that could plausibly address arbitrary polynomial degree.

The current paper supplies neither step. It is therefore a strong local tool
and a precise source of numerical geometry, but not a derivation of Schanuel's
conjecture.

## 7. Primary sources

- Hexagon preprint: <https://hexagonmath.org/2611.00703v1>
- Reproducibility repository: <https://github.com/telaviv/log-products-irrationality>
- Calegari--Dimitrov--Tang preprint: <https://arxiv.org/abs/2408.15403>

