# Witt determinant cancellation and the exponential-section denominator

## 1. Ambient Witt translation has unit determinant

Let `W_n` be the length-`n+1` p-typical Witt scheme. Its addition
polynomials have triangular form

```text
S_i(X,Y)=X_i+Y_i+Q_i(X_0,...,X_(i-1),Y_0,...,Y_(i-1)).
```

### THEOREM 1.1 (Witt translation determinant)

For every fixed Witt vector `Y`, translation `X |-> S(X,Y)` has Jacobian

```text
det(dS/dX)=1.
```

### Proof

The ghost recursion determining `S_i` is triangular, and the only occurrence
of `X_i` in `S_i` is the term `X_i` with coefficient one. Thus the Jacobian
is triangular with unit diagonal. QED.

This proves that the coefficient explosion in `28` cancels on the full
exterior determinant of Witt space. It is caused by restricting translation
to the Teichmuller curve, not by the ambient group law.

## 2. The complex exponential forces a nonintegral section

Over a ring in which `p` is invertible, ghost coordinates identify Witt
space with affine space. To lift

```text
y=exp(x)
```

compatibly with the Teichmuller vector `[y]`, whose ghost components are
`y^(p^j)`, the additive Witt vector `L_p(x)` must satisfy

```text
ghost_j(L_p(x))=p^j x.
```

Then, at every ghost level,

```text
exp(ghost_j(L_p(x)))=exp(p^j x)=y^(p^j).
```

This is the unique ghost-compatible Witt lift of the ordinary complex
exponential graph.

Write

```text
L_p(x)=(a_0(x),a_1(x),...),  a_0=x.
```

The recursion is

```text
p^n a_n(x)
 = p^n x-sum_(i=0)^(n-1) p^i a_i(x)^(p^(n-i)).
```

## 3. Exact denominator theorem

### THEOREM 3.1

The polynomial `a_n` has degree `p^n`. If `ell_n` is its leading
coefficient, then

```text
v_p(ell_n)=-(p^n-1)/(p-1).
```

In particular the coefficient denominator of `a_n` is divisible by

```text
p^((p^n-1)/(p-1)).
```

### Proof

Put

```text
e_i=(p^i-1)/(p-1).
```

Assume inductively `v_p(ell_i)=-e_i`. In the leading-coefficient recurrence,
the valuation of the term indexed by `i<n` before division by `p^n` is

```text
i-e_i p^(n-i).
```

As `i` increases this quantity strictly decreases, since the difference
between consecutive values is `p^(n-i-1)-1`, positive for `i<n-1`.
Therefore the unique lowest-valuation term is `i=n-1`; no cancellation is
possible. After division by `p^n` its valuation is

```text
-1-p e_(n-1)=-e_n.
```

The base case is `ell_0=1`. QED.

For `p=2`, the denominator exponents are

```text
1,3,7,15,31,63,...,
```

exactly `2^n-1`.

## 4. Exact verification

The checker

```text
python ax-schanuel-route/tools/check-witt-translation-exp-section.py
```

does two independent computations:

1. it constructs the universal length-four 2-typical addition polynomials
   and verifies symbolically that the translation Jacobian is one;
2. it constructs the ghost-compatible polynomials `a_n` through level six
   and verifies denominator exponent `2^n-1`.

## 5. Consequence for arithmetic-jet approaches

### BARRIER WITT-EXP-SECTION

Passing to the full Witt or arithmetic-jet space removes the determinant
height of translation, but the unique section compatible with the ordinary
complex exponential has exponentially growing p-denominators. Restricting
the unit ambient determinant to that section restores the cost found in the
termwise Witt calculation.

Thus an arithmetic-jet proof cannot merely combine:

```text
unit Witt translation determinant
        +
ghostwise complex exponential.
```

It must provide an additional integral comparison, such as a prismatic or
divided de Rham lattice, whose denominator is strictly smaller than
`p^((p^n-1)/(p-1))`, or an analytic contraction which dominates that exact
amount.

## 6. Revised target

### TARGET PRISMATIC-EXP-COMPARISON

Construct an integral filtered object whose rational/complex realization has
ghost components `(p^j x,y^(p^j))`, whose special fiber retains Cartier rank,
and whose determinant comparison with the ordinary exponential graph has
normalized denominator strictly below

```text
(p^n-1)/(p-1) log p.
```

Theorem 3.1 is the benchmark any claimed prismatic, delta-ring, or
arithmetic-jet improvement must beat.
