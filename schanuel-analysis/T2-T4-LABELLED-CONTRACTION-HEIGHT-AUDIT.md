# T2--T4 labelled contraction height audit

Date: 2026-11-25

## 1. Outcome

The desired height estimate follows from a genuinely local statement, but
that local statement is not presently proved by the T4 construction.  The
first missing datum is not a Smith invariant.  It is the matrix of the
**one-step recursive lift** through the fixed relation resolution in the
original labelled bases.

This note emits the universal local form of the endpoint blocks and proves a
quantitative labelled-contraction lemma.  It also identifies a minimal
checkable condition on the missing lift.  Under that condition,

```text
log(1+||H_L||_1)=O_p(A log(A+B+2)),
```

and the same bound holds for the resulting extension null-homotopy.  The
condition is not replaced by abstract Smith existence.

## 2. Labels and local endpoint blocks

Fix a based graded free resolution of the relation model after the one fixed
localization.  A prolonged cell has label

```text
alpha=(e,n,k,I,u,v,sigma),                            (2.1)
```

where `e` is additive degree, `n` multiplier degree, `k` jet order, `I` a
Koszul subset, `(u,v)` a resolution degree and basis label, and `sigma` is
an interior or one of the four face labels.  Order cells first by `e`, then
by the remaining fixed labels.  Let `E` be the forward closure of the low
degree, relation, constant, and four-face labels, and let `G` be the
remaining graded bulk.  After cancelling the literally common part of `G`,
write `Y_raw` for the surviving raw analytic target rows and `X_raw` for
their source block.

In these bases the actual differential has the local form

```text
d=d_0+delta,                                          (2.2)
```

with the following elementary entries.

```text
Koszul:       (e,n,k,I,u,v) -> (e+a,n,k,I\{i},u,v),
               coefficient sign(I,i), symbol Y_i^a;

resolution:   (e,n,k,I,u,v) ->
               (e+|gamma|,n,k,I,u-1,w),
               coefficient c_(w,v,gamma)
               from the fixed polynomial resolution matrix;

Spencer:      (e,n,k,I,u,v) -> (e-1,n-1,k-1,I,u,v),
               coefficient -k*n
               in the monomial/divided-power normalization;

truncation:    the same arrows, with the target relabelled by the crossed
               face whenever it exits the rectangle.                 (2.3)
```

Fixed coordinate changes can add finitely many arrows with the same bounded
degree displacement.  They belong in (2.3), with their literal coefficients,
not in an unspecified change of Smith basis.

Let `i_raw,i_E` be the surviving coordinate inclusions and `p_raw,p_E` the
target projections after common based bulk cancellation.  The blocks
requested by the extension reduction are therefore emitted locally as

```text
R_N=p_E d i_E,       C_N=p_raw d i_E,                (2.4)
```

followed by the already proved core transport on the raw rows.  Equivalently,
an entry of `R_N` or `C_N` is the signed sum of the arrows (2.3) joining its
two labels.  Forward closure is exactly

```text
p_E d i_raw=0,                                        (2.5)
```

which gives the zero lower-left block in the augmented endpoint matrix.
The truncation coupling may also be read directly from

```text
epsilon_T=P_T[d(1-Q_T)h+h(1-Q_T)d]I_T;               (2.6)
```

each nonzero term is a labelled path which crosses one of the four faces and
returns.  Formulas (2.3)--(2.6) are an algorithm for emitting the matrices
once the resolution and the one-step lift matrices are supplied.

## 3. A constructive graded contraction

There is a useful construction which avoids arbitrary strandwise
splittings.  On the monomial Koszul complex for
`Y_1^a,...,Y_ell^a`, match a monomial outside the box
`0<=deg_(Y_i)<a` using the first index with exponent at least `a`.
The matching coefficient is `1`.  It gives a based contraction onto the box
complex `T_a`.

Tensor with the fixed free resolution `P_bullet`.  Treat its differential as
a perturbation.  It strictly changes the bounded resolution degree, so its
perturbation series has length at most `pd(P_bullet)+1`, independent of
`A,B`.  Every resolution matrix is a fixed finite polynomial matrix.  In
monomial coordinates its local column norm is therefore `O_p(1)`.  After
clearing the finitely many fixed denominators once, this produces an
integral graded homotopy `h_0` and a fixed integer `D_p` satisfying

```text
d_0 h_0+h_0 d_0=D_p id                              (3.1)
```

on every high-degree graded strand, with

```text
||h_0||_1 <= C_p.                                    (3.2)
```

Here `D_p` may be enlarged by a fixed power depending only on the chosen
resolution; this does not affect the notation or the Roy exponent scale.
Above `ell(a-1)+beta_p`, the box complex has no labels, so the transferred
projection is zero and (3.1) is a genuine contraction.

This construction strengthens the nonquantitative sentence “choose
splittings strand by strand” in the existing lower-order lift.  It does not,
however, construct the actual lower-order relation lift `delta`.

## 4. Quantitative labelled perturbation lemma

Let a based complex have a filtration of length `L`, let (3.1) hold, assume
`h_0^2=0`, and suppose

```text
d=d_0+delta,  d^2=0,
delta strictly lowers the filtration,
(delta h_0)^L=0.                                     (4.1)
```

Then the integral labelled homotopy

```text
H_L=sum_(r=0)^(L-1) (-1)^r D_p^(L-1-r)
                         h_0(delta h_0)^r             (4.2)
```

satisfies

```text
d H_L+H_L d=D_p^L id.                                (4.3)
```

This is the finite homological-perturbation identity after multiplying the
rational contraction by `D_p^L`.  No Smith transition matrix occurs.

For the induced column `1`-norm, termwise submultiplicativity gives

```text
||H_L||_1
 <=sum_(r=0)^(L-1) D_p^(L-1-r)
                    ||h_0||_1^(r+1)||delta||_1^r,    (4.4)

log(1+||H_L||_1)
 <=log(L+1)+L[log(D_p+1)+log(1+||h_0||_1)
                         +log(1+||delta||_1)].        (4.5)
```

Consequently the following local condition is sufficient:

> **LCL.** In the labels (2.1), the actual recursive lift is a bounded-band
> sum of elementary arrows, lowers additive filtration by at least one, and
> has at most `C_p(A+B+2)^c_p` absolute column sum.

Since the forward-closed endpoint has `L=O_p(A)`, (3.2), (4.5), and LCL give

```text
log(1+||H_L||_1)=O_p(A log(A+B+2)).                  (4.6)
```

The face block (2.3) has polynomial column norm.  Hence composing `C_N` with
`H_L` gives the labelled solution of the denominator-cleared extension
equation with the same logarithmic scale.  Evaluation compatibility follows
from the chain augmentation identity, as in the augmented extension-block
reduction.

LCL is deliberately a local column bound.  It neither asks for a determinant
nor multiplies a cost by the Hilbert rank.

## 5. The first concrete gap

`T4-LOWER-ORDER-SPENCER-LIFT.md` currently says that, at each resolution
degree, a failure cycle has a preimage in the acyclic projective bulk.  It
does not specify that preimage in the bases (2.1).  Thus it supplies neither

```text
delta_(beta,alpha)
```

nor a bound on the number and size of its nonzero entries.  The ambient
Spencer arrow `-kn` is polynomial, but this alone does not bound its chosen
lift through `C_rel`.  This is the first missing coefficient datum.  Until it
is emitted, (2.4) cannot produce the actual numeric `R_N,C_N`, and LCL is an
additional hypothesis rather than a proved property.

Strict filtration lowering alone is insufficient: a one-step arrow may have
an arbitrarily large coefficient.  The exact checker includes a family with
the same labelled support and nilpotence depth but an unrestricted
coefficient, demonstrating that support and Smith exponent do not imply
(4.6).

The smallest sufficient repair is therefore:

1. fix one based integral free resolution for the actual relation prime;
2. give a finite-stencil lifting rule for each elementary Spencer arrow;
3. verify the chain squares and the augmentation on that stencil;
4. prove its absolute column sum is polynomial in `A+B`;
5. close the four crossed-face labels under this same stencil.

Items 2--4, not the abstract existence of a resolution or a Smith normal
form, are the unresolved quantitative contraction obligation.

## 6. Exact checker

`computations/t2_t4_labelled_contraction_height.py` verifies the finite
geometric formula and its norm bound in exact integer arithmetic for a
nontrivial family of labelled lowering matrices.  It also checks forward
closure for the emitted block template and exhibits the unrestricted-arrow
counterfamily.  The checker validates the lemma and the location of the
missing input; it does not pretend to instantiate an unspecified relation
resolution.
