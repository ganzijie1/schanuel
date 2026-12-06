# 720. The circuit cofactor line replaces numerical `Omega_exp`

Note 719 retracts the attempt to impose exponential horizontality directly
in absolute differentials at a numerical fibre.  The correct differential
object already exists on the generic minimal circuit.

## 1. Generic logarithmic defect map

Let a minimal counterexample of arity `n` have Zariski locus

```text
W subset G_a^n x G_m^n,
K = Qbar(W),
dim W = n-1.
```

On `K`, define

```text
omega_i = d y_i / y_i - d x_i
```

and the `K`-linear map

```text
Phi_W : K^n -> Omega_(K/Qbar),   e_i |-> omega_i.
```

Unlike the retracted numerical quotient, this is formed before any
specialization of `y_i` to algebraic constants.

## 2. Rank and the canonical line

Notes 408 and 430 prove that `W` is a defect-one circuit and that

```text
rank_K(Phi_W) = n-1.
```

Indeed, lower rank would give a positive-dimensional common kernel of the
closed forms `omega_i`.  Frobenius integration would produce a leaf on which
all `y_i exp(-x_i)` are constant.  Since their selected values equal one,
the leaf would lie in the exponential graph, contradicting isolation of the
minimal counterexample.

Thus

```text
C_K = ker(Phi_W)
```

is a canonical one-dimensional `K`-line.  Its maximal-minor coordinates give
the cofactor map `kappa_W : W --> P^(n-1)`.

## 3. The line genuinely moves

Notes 431--433 prove that `kappa_W` is nonconstant.  A constant algebraic
cofactor vector integrates, after resolving logarithmic divisors, to an
algebraic-coefficient linear form in logarithms of algebraic numbers at the
selected point.  Baker's theorem makes every nonzero such form
transcendental, while the integrated function is algebraic.  Rational
independence excludes the zero case.

Consequently some ratio `t=C_i/C_j` is a nonconstant rational function on
`W`.  Note 434 includes it in a separating transcendence basis and obtains a
finite etale map

```text
tau : W^o -> U subset A^(n-1).
```

The selected value `t(p)` is transcendental, so every nonzero polynomial
over `Qbar` is automatically nonzero there.  This supplies generic
nonvanishing, but not an arithmetic product formula.

## 4. Correct arithmetic target

The replacement for the old `Omega_exp` functional is therefore not a
functional on a specialized quotient.  It is an integral interpolation or
Gauss--Manin operator contracted with `C_K` before specialization.

A complete certificate must show:

1. the contracted determinant is a nonzero rational section over `U`;
2. its source lattice is primitive after inserting the cofactor coordinates;
3. algebraic points `b_N in U(Qbar)` have a selected etale lift approaching
   the exponential sheet with the required collision order;
4. all other lifts and conjugate embeddings satisfy a height bound smaller
   than the selected archimedean saving; and
5. the norm of the contracted determinant remains nonzero.

Items 1 and the qualitative part of 5 can often be handled because `t(p)` is
transcendental.  Items 3--4 are the remaining quantitative specialization
problem.  This formulation avoids both errors of Notes 712--713: it neither
specializes differentials prematurely nor replaces `Const(D)` by `Qbar`.

## Status

- `THEOREM`: the generic defect map has rank `n-1`.
- `THEOREM`: its cofactor line is algebraic and nonconstant.
- `REDUCTION`: a primitive contracted determinant with clauses 1--5 excludes
  the minimal circuit.
- `TARGET`: prove the quantitative selected-lift norm estimate in clauses
  3--4.
