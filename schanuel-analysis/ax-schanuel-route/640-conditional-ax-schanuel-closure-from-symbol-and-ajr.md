# Conditional Ax--Schanuel closure from symbol normality and AJR

## 1. Hypotheses

Assume Schanuel is false and choose a Q-linearly independent counterexample
`a=(a_1,...,a_n)` of minimal arity. Put

```text
p=(a,exp(a)),   W=Zcl_Qbar(p),   dim W=n-1.
```

The following two finite hypotheses are sufficient.

### (SYM) Pointed symbol normality

For every jet depth `T`, the cone/Koszul homology-first construction has a
filtered symbol comparison whose collision blocks are the Casimir--Ferrers
blocks of Note 630, with nonzero terminal determinant. The comparison is
faithful at the selected point `p` and produces the finite interpolation rows
used below.

### (AJR) Arithmetic jet realization

For the finite relation generators of `W`, the branch-labelled number-field
comparison package of Note 616 exists and supplies vanishing certificates for
all Tate jets in the relevant degree boxes.

The two hypotheses are logically separate: (SYM) is local/analytic and
representation-theoretic, while (AJR) is arithmetic and branch-sensitive.

## 2. Finite grid consequence

By (AJR), for every generator `f_j` and every multi-index in its degree box,

```text
per(delta^alpha f_j)=0.
```

The horizontal Taylor formula in the labelled Tate coordinate therefore gives

```text
f_j(a+2*pi*i*k, exp(a))=0
```

for every integer vector `k` in the finite interpolation grid. Because (SYM)
gives a faithful nonzero terminal determinant, the finite grid map has the
expected full rank and the grid values are not all annihilated by an accidental
extra relation.

Multivariate finite-difference interpolation now implies that the algebraic
closure `W` contains the affine span of the grid packet. Taking a grid with
`n+1` affinely independent directions gives an `n`-dimensional affine subset of
`W`.

This contradicts `dim W=n-1`.

## 3. The Ax--Schanuel role

The geometric input is used twice:

1. lower-arity Qbar-Ax--Schanuel excludes every positive-dimensional branch of
   `W intersect Gamma_n`, so the minimal counterexample is an isolated point;
2. differential Ax--Schanuel rules out any alternative pointed radial-stable
   obstruction of dimension at most `n`.

Thus the only surviving route to a contradiction is precisely the finite AJR
package applied to the symbol-normal determinant. No infinite Tate stability or
unproved generic specialization is used.

## 4. Closure theorem

```text
lower-arity Qbar-AS
 + pointed Casimir--Ferrers symbol normality
 + finite AJR_N
 => no minimal Schanuel counterexample.
```

Consequently these three hypotheses imply Schanuel's conjecture.

## 5. Exact remaining tasks

The current work has established:

- the associated-graded Casimir--Ferrers determinant (Note 630);
- the finite coefficientwise Casimir lift on local chart homology (Note 638);
- reflection and pairing compatibility (Note 637).

Still open are:

1. global symbol comparison from the homology-first quotient to the selected
   central rows;
2. a genuine AJR construction at the selected transcendental fibre;
3. the affine-to-homogeneous constant-tuple induction in lower-arity Qbar-AS.

The theorem is conditional and makes no claim that these three remaining tasks
have already been proved.
