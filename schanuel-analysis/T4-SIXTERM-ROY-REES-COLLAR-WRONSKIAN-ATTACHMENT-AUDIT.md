# T4 six-term Roy--Rees collar Wronskian attachment audit

Date: 2026-11-27

## 0. Verdict

The analytic Roy rows attach to the literal relative-Rees returned cylinder
without a divided-derivative identification.  The correct identity is the
ordinary-derivative identity

```text
ev_(V=log 3) coeff_(f^i) Theta_H(P)
  = D_an^i [P(log 3+t,3 exp(t))]_(t=0).                (0.1)
```

It holds column by column for the same `P`.  Analytic division by `i!` is
not integral and is not used below.

Let `R:I_H->Q_H` be the returned block, let `L:Q_H->R_0^H` select the
constant residue coordinate in every normal layer, and write `S=L^T`, so
`LS=I_H`.  The literal cylinder rows are

```text
B=[-R^T,I],             C=[L,LR],
G_Rees=I_H+(LR)(LR)^T.                                (0.2)
```

For one Roy polynomial put `q=D^a P` and take the same-column multiplier
flag

```text
P_j=Z^j q,              0<=j<H.
```

Its raw/Rees coefficient matrix is `Theta=S W`, where

```text
W_(i,j)=(D^i P_j)(V,3).
```

Replace the `H` selected coefficient columns in the explicit collar chart
by these `H` raw columns and keep every private collar.  The resulting
literal square matrix has the exact factorization

```text
det [[I,-R^T S W],[LR,W]]
  =det(G_Rees) det(W)
  =det(G_Rees) (product_(j=0)^(H-1) j!) q(V,3)^H.     (0.3)
```

Thus the collar correction neither destroys the Wronskian nor changes its
columns.  It multiplies it by the already controlled Rees Gram determinant.
The factorial and Gram costs are both `O(H^2 log H)` or smaller; with
`H=N^(3/5+o(1))` their exponent is `6/5<27/20`.

Equation (0.3) closes the same-column analytic attachment **over the
coefficient base ring**.  It is not yet the final rational Tate certificate.
In the actual relation presentation the base contains the residual variable
`V`; hence (0.3) first gives a nonzero element of a localization of `Z[V]`,
not automatically a nonzero integer.  The remaining theorem must identify
this exact determinant section with the `TSym` Tate determinant line and its
finite-place lattices.  Taking an arbitrary nonzero coefficient, or merely
evaluating at `V=log 3`, does not prove that adelic comparison.

```text
ROY_ANALYTIC_ORDINARY_LIFT_SAME_COLUMNS:       PROVED
ANALYTIC_DIVIDED_LIFT_INTEGRAL:                FALSE_FOR_H>=3
RAW_WRONSKIAN_COLUMNS_IN_LITERAL_COLLAR:       CONSTRUCTED
COLLAR_CHART_DETERMINANT:                      det_G_REES_times_det_W
COLLAR_DESTROYS_WRONSKIAN_NONVANISHING:        FALSE
COLLAR_CHANGES_ROY_COLUMNS:                    FALSE
FACTORIAL_AND_GRAM_COST_EXPONENT:              6/5
COEFFICIENT_BASE_CERTIFICATE:                  NONZERO_OVER_LOCALIZED_Z[V]
SAME_SECTION_TSYM_TATE_ADELIC_COMPARISON:      OPEN
SCHANUEL_PROVED:                               FALSE
```

## 1. Ordinary analytic lift

Set

```text
D=partial_Z+W partial_W,
gamma(t)=(V+t,3 exp(t)).
```

The chain rule gives `d/dt(P gamma)=((DP) gamma)`.  Iteration gives

```text
d^i/dt^i P(V+t,3 exp(t))|_(t=0)=(D^iP)(V,3).          (1.1)
```

On the other hand

```text
Theta_H(P)=sum_(i=0)^(H-1) f^i(D^iP)(V,3).
```

Coefficient extraction in the `f`-adic basis therefore proves (0.1).  The
word Hasse on the left refers to integral normal-layer coefficient
extraction.  It does not turn the analytic ordinary derivative on the right
into `D^i/i!`.

For example `P=W` has second ordinary value `3` and divided value `3/2`.
The only universal row normalization from ordinary to divided rows is
`diag(1/i!)`, which is nonintegral from order two.  The valid integral
comparison retains ordinary rows and owns the one-time factorial index.

## 2. Existence of a nonzero Wronskian seed

Write `P=sum_(j=0)^B p_j(Z)W^j`.  The map

```text
P |-> ((D^aP)(V,3))_(0<=a<=B)
```

is injective on the complete coefficient block: its operator--Vandermonde
determinant is

```text
[3^(B(B+1)/2) product_(j=1)^B j!]^(A+1).
```

Hence every nonzero Roy polynomial has some `a<=B` for which
`q(V,3)=(D^aP)(V,3)` is a nonzero polynomial.  Since `log 3` is
transcendental, `q(log 3,3)` is then nonzero.  Taking the halo
`a,...,a+H-1` inside the declared Roy derivative range supplies the
entrywise smallness of every entry of `W`.

The standard derivation identity `DZ=1` gives

```text
det W=(product j!) q(V,3)^H.                           (2.1)
```

No generic choice of `H` independently small auxiliary polynomials is
needed.

## 3. Literal collar determinant

The raw columns enter the `Q_H` coordinate block as `S W` and have zero
private-collar coordinate.  Selecting all private collar columns first and
then the raw columns gives

```text
M_raw=
 [[I,  -R^T S W],
  [LR,       W ]].                                    (3.1)
```

Taking the Schur complement of the upper-left identity yields

```text
W+(LR)R^T S W
 =[I_H+(LR)(LR)^T]W
 =G_Rees W.                                           (3.2)
```

This proves (0.3) over every commutative characteristic-zero base ring.
It also explains why the naive rows `[L,0]` are not admissible: they fail to
annihilate the returned boundary and would omit precisely the Gram factor.

At a real specialization, `G_Rees` is positive definite and
`det G_Rees>=1` for an integral fixed presentation.  Algebraically it is
nonzero because the same real specialization is positive.  The raw chart
therefore has exactly the Wronskian nonvanishing condition and no additional
rank loss.

## 4. Budget and exact remaining boundary

The ordinary Wronskian owns

```text
log product_(i=0)^(H-1) i!=O(H^2 log H).
```

The fixed-relation Rees Gram has the same or smaller logarithmic order by
Hadamard.  With `H=N^(3/5+o(1))`, both have exponent `6/5`, leaving margin
`3/20` below `u=27/20`.  They are paid on one top chart, not once per Gamma
cell.

What remains is a based comparison of the determinant represented by (0.3)
with

```text
det(TSym^h H^1(E)(2))=Z(3h(h+1)/2)
```

at every place.  It must include the residual `V` coefficient lattice,
monic/Jacobian denominators, the `I_21` normalization and the two-dimensional
bad intersections.  Until that comparison is constructed, (0.3) is a
same-column coefficient-ring determinant, not an adelic product-formula
contradiction.

## 5. Reproduction

Run

```text
python computations/check_t4_sixterm_roy_rees_collar_wronskian_attachment.py
```

The checker verifies (0.1), the failure of integral divided rows, the
Wronskian identity, the literal block determinant (0.3), nonzero seed
selection on finite coefficient boxes, and the exponent ledger.
