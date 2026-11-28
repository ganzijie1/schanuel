# T4 six-term rank-r relative-Rees Schur--Hasse audit

Date: 2026-11-27

## 0. Verdict

The labelled relative-Rees returned cylinder admits literal integer rows
`B,C` for the full rank

```text
r=h+1=H.                                                (0.1)
```

They realize exactly the quotient Gram required by the rank-`r`
Cauchy--Binet selector; no rank-one scalar `a_N` is used.

Let the top coefficient cylinder have

```text
R:I_H -> Q_H,
D=[-R;I]:I_H -> V_H=Q_H direct-sum I_H.                (0.2)
```

Here the second component is the private returned collar.  Choose the `H`
normal Hasse coordinates by a based coordinate selector
`L:Q_H->Z^H`, with `LL^T=I_H`.  Define actual rows on the literal cylinder
target by

```text
B=D^T=[-R^T,I],
p=[I,R]:V_H -> Q_H,
C=L p=[L,LR].                                           (0.3)
```

Then

```text
C D=0,       C B^T=0,                                  (0.4)
```

so `C` is the vector Hasse augmentation corrected across the actual
returned boundary.  The naive row `[L,0]` fails (0.4) whenever `LR!=0`.

Writing `P_B` for orthogonal projection onto `ker B_R`, one obtains the
exact same-object formula

```text
G_Rees=C P_B C^T
      =C C^T
      =L(I+R R^T)L^T
      =I_H+(LR)(LR)^T.                                  (0.5)
```

Consequently

```text
G_Rees >= I_H,       det G_Rees>=1.                    (0.6)
```

These are the literal Euclidean coordinates used by `B,C`; no
non-orthogonal Smith equivalence is substituted into the Gram.

There is also an explicit nonzero integer chart.  Let `S` be the `H`
selected `Q_H` coordinate columns of `L`, and let `K` contain every private
collar column.  For `J=S union K`, block elimination gives

```text
E_J=abs(det([B;C]_J))=det G_Rees>=1.                   (0.7)
```

Thus the full top exterior is already an integer certificate.  The external
raw Roy augmentation now has an exact same-column ordinary-derivative
attachment, and its Wronskian columns give the raw collar determinant
`det G_Rees det W`.  Analytic division by factorials is not integral.  The
remaining interface is the comparison of this coefficient-base determinant
with the same `TSym` Tate rational section and finite-place lattices.

```text
ACTUAL_RETURNED_CONSTRAINT_ROWS_B:                 CONSTRUCTED
ACTUAL_VECTOR_HASSE_COCYCLE_ROWS_C:                CONSTRUCTED
FULL_TOP_EXTERIOR_RANK:                            H=h+1
NAIVE_HASSE_ROWS_KILL_RETURNED_BOUNDARY:           FALSE
COLLAR_CORRECTED_HASSE_ROWS_KILL_BOUNDARY:         TRUE
SCHUR_EQUALS_RELATIVE_REES_QUOTIENT_GRAM:          PROVED_EXACT
RELATIVE_REES_QUOTIENT_GRAM_LOWER_BOUND:           G_REES>=I_H
EXPLICIT_ACTUAL_CHART_INTEGER:                     E_J=det_G_REES>=1
RETURNED_PRIVATE_COLLARS_ARE_IN_B:                 TRUE
RANK_ONE_A_N_DESCENT_USED:                         FALSE
RAW_TO_REES_ALGEBRAIC_HASSE_SQUARE:                COMMUTES_EXTERNAL_ARROW
RAW_THETA_IDENTITY_MINOR_WITH_ORDINARY_D:           FALSE_FACTORIAL_DIAGONAL
RAW_THETA_IDENTITY_MINOR_WITH_INTEGRAL_HASSE_D:     TRUE
CURRENT_RAW_AUGMENTATION_CHECKER_PROVES_OPERATOR_IDENTITY: FALSE
SAME_COLUMNS_ANALYTIC_ORDINARY_EVALUATION_IDENTITY: PROVED
SAME_COLUMNS_ANALYTIC_DIVIDED_EVALUATION_INTEGRAL: FALSE_H_GE_3
RAW_COLLAR_WRONSKIAN_DETERMINANT:                  det_G_REES_times_det_W
COEFFICIENT_BASE_TO_TSYM_TATE_SAME_SECTION:        OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Actual rows and the forced collar correction

The degree-zero returned cylinder boundary is the actual differential (0.2).
Its transpose supplies the constraint rows `B`; all private collars occur
as the identity block of `B`.  In particular

```text
rank B=rank I_H,
SNF_nonzero(B)=1^(rank I_H).                          (1.1)
```

The cylinder quotient map is `p=[I,R]`, because

```text
p(-Rz,z)=0.                                            (1.2)
```

Therefore a Hasse readout `L` on the retained thick coefficient object has
the unique pullback

```text
C=L p=[L,LR]                                           (1.3)
```

through this declared quotient.  Equations (1.2)--(1.3) prove (0.4).
Moreover `C` is primitive: its first block contains the coordinate selector
`L`, hence it has an `H x H` identity minor.

By contrast,

```text
[L,0]D=-LR.                                            (1.4)
```

The collar component `LR` is thus not an optional metric improvement.  It
is exactly the correction required for the vector Hasse rows to descend to
the actual cylinder homology.

For the complete Gamma/four-face endpoint, order coordinates so that the
literal top Gamma row in the constant four-face coordinate comes last.  All
bulk boundaries have zero component in this top channel.  Choose any
independent actual bulk constraint rows `B_bulk`; then

```text
B_total=diag(B_bulk,B),       C_total=[0,C].            (1.5)
```

The private collars remain in `B`, and orthogonal projection splits.  Thus
the Schur complement of `B_total,C_total` is still exactly (0.5).  Removing
dependent bulk rows does not change their real row space or `ker B_total`.

## 2. Exact quotient Gram

Since `CB^T=0`, every row of `C` already lies in `ker B`.  Hence

```text
C P_B=C.                                               (2.1)
```

Using (0.3),

```text
C C^T=[L,LR][L^T;R^T L^T]
     =LL^T+LRR^TL^T
     =I_H+(LR)(LR)^T,                                  (2.2)
```

which proves (0.5).  Formula (2.2) is precisely the dual quotient metric
transported by the based quotient `p:V_H/im D -> Q_H`.  It is not the
ambient `Q_H` Gram guessed independently of the returned differential.

For every real vector `v`,

```text
v^T G_Rees v=||v||^2+||R^T L^T v||^2>=||v||^2.         (2.3)

```

All eigenvalues are at least one, proving (0.6).  In the degree-one normal
model `f=U`, `R e_a=a e_(a-1)` for `1<=a<H`, and `L=I_H`; hence

```text
G_Rees=diag(2,5,10,...,1+(H-1)^2,1),
det G_Rees=prod_(a=1)^(H-1)(1+a^2).                    (2.4)
```

This also gives `det G_Rees>=((H-1)!)^2`, but only the uniform lower bound
one is needed for the selector.

## 3. The explicit full-rank integer chart

Let `S` be the coordinate set selected by `L`; thus `L[:,S]=I_H`.  Take all
collar columns `K`.  In the column order `(K,S)`, the chart matrix is

```text
[B;C]_(K,S)=
  [[I,       -R^T L^T],
   [LR,       I_H     ]].                              (3.1)
```

Its Schur complement across the upper-left identity block is

```text
I_H+(LR)(R^T L^T)=G_Rees.                              (3.2)
```

This proves (0.7), including integrality and nonvanishing.  It is an
explicit chart, stronger than an existential averaging choice.  Applying
the rank-`H` Hodge/Cauchy--Binet construction to this same `B,C,J` gives

```text
(Lambda^H C)(omega_J)=E_J=det G_Rees !=0.              (3.3)
```

No primitive scalar return, Bezout synthesis or rank-one Common--Roy
generator appears.  The `H` Hasse rows enter simultaneously through their
top exterior.

The entry height of `B,C` is bounded by `max(1,||R||_infinity)`.  For fixed
principal `f`, this is `O_f(H)`, hence logarithmic height `O_f(log H)`.
For `f=U`,

```text
log E_J=sum_(a=1)^(H-1) log(1+a^2)=O(H log H),          (3.4)
```

with synchronized exponent `3/5`.  The general chart determinant has the
same upper exponent for fixed `f` by Hadamard.  This is a single top-channel
chart; it does not repeat the returned charged minor on all Gamma cells and
therefore does not incur the forbidden exponent `9/5`.

One may formally shear the unit-collar coordinates so that the constraint
rows look like `[B_0,0]` and the augmented rows like `[C_0,I_H]`.  This
immediately suggests `I_H+C_0P_0C_0^T`.  The shear is generally not
orthogonal, however, so it may not be used to transport the Euclidean Schur
Gram without also transporting the metric.  Equations (2.1)--(2.2) compute
the same formula in the literal unsheared cylinder metric and therefore
justify the lower bound without this hidden metric substitution.

## 4. Minimal raw-to-analytic commuting diagram

Let `W_N` be the selected rank-`H` raw Roy lattice and let

```text
A_ext:W_N -> Q_H subset V_H,       P |-> (Theta_H(P),0) (4.1)
```

be the already constructed external raw-to-Rees augmentation.  The actual
cylinder readout satisfies the algebraic square

```text
                 A_ext
       W_N -----------------> V_H
        |                       |
   L Theta_H                    | C=[L,LR]
        |                       |
        v                       v
       Z^H -------------------> Z^H
                    identity

C A_ext=L Theta_H.                                      (4.2)
```

Thus the fact that `A_ext` is not an original production differential does
not prevent construction of actual `B,C` or the quotient Gram.  The exact
same-column analytic identity is the ordinary-derivative identity

```text
RoyAnalyticOrdinaryLift:
  for the same H raw columns P_j used in the chart,
  ev_an(L Theta_H(P_j))
    = (D_an^k q_(P_j)(z_0))_(0<=k<h).                  (4.3)
```

For `q_P(t)=P(log 3+t,3 exp(t))`, (4.3) follows directly from the chain
rule and holds for each identical `P_j`.  Taking
`P_j=Z^jD^aP_N` gives the proved Wronskian matrix and Roy halo smallness.
Keeping every private collar, block elimination gives

```text
det M_raw=det G_Rees det(D^iP_j)
         =det G_Rees (product j!)q(z_0)^H.             (4.4)
```

Thus the same-column ordinary analytic inference and its literal collar
attachment are proved.  The remaining comparison is from (4.4), initially
over the residual coefficient base, to the same `TSym` Tate section at
every place.

There is a further normalization point behind the word "Hasse".  For the
normal monomial flag `1,x,...,x^(H-1)`, ordinary derivatives at zero give

```text
(partial^a x^b)|_(x=0)=b! delta_(a,b),                 (4.4)
```

whose Smith factors are `0!,1!,...,h!`; this is not an identity minor once
`h>=2`.  Integral Hasse derivatives
`partial^[a]x^b=binom(b,a)x^(b-a)` do give the identity matrix.  The current
synchronized raw-augmentation checker inserts an identity flag directly;
it does not construct either operator or prove that the `D^a` written in
its formula means the integral Hasse operator.  Thus the exact status is:

```text
endpoint coordinate selector L:             literal identity minor;
raw polynomial flag with ordinary D^a:      factorial diagonal;
raw polynomial flag with Hasse D^[a]:       identity minor;
normal f-layer coefficient = ordinary Roy row: exact same-column identity;
ordinary Roy row / a!:                     nonintegral for a>=2.
```

There is no universal integral conjugacy that removes the factorials.  The
correct construction keeps ordinary Roy rows and pays `product a!` once.
At synchronized depth its logarithmic exponent is `6/5<27/20`.

## 5. Smith and selector ledger

The exact integral data are:

1. `D=[-R;I]` has only unit nonzero Smith factors;
2. `B=D^T` has only unit nonzero Smith factors;
3. `C=[L,LR]` is primitive of row rank `H`;
4. `[B;C]_J` has determinant `+-det G_Rees`, which is a nonzero integer;
5. the Schur determinant identity is

```text
det([B;C][B;C]^T)=det(BB^T) det G_Rees.                (5.1)
```

The generic rank-`H` selector contributes
`log binom(n-s,H)=O(H log N)=N^(3/5+o(1))`.  For the
explicit chart (3.1), no chart search is required.  Neither calculation
uses a rank-one `a_N`.

## 6. Exact scope

Closed:

- literal actual returned constraint rows and corrected vector Hasse rows;
- full rank `H=h+1`;
- exact Schur/relative-Rees quotient Gram identification;
- positive-definite lower bound and explicit integer chart;
- private-collar Smith and height accounting;
- the algebraic external-augmentation square;
- the same-column ordinary Roy lift and raw collar Wronskian determinant.

Open:

- global controlled monic charts for an arbitrary multivariate relation
  prime and their overlap data;
- the comparison of (4.4) with the same `TSym` Tate rational section and
  all of its local lattices;
- the final all-place product-formula assembly.

Accordingly this audit closes the algebraic rank-`H` Schur bridge, not Gate I
or Schanuel's conjecture.

## 7. Reproduction

Run

```text
python computations/check_t4_sixterm_rankr_relative_rees_schur_hasse.py
```

The checker verifies (0.2)--(0.7), the explicit chart, Smith factors, bulk
orthogonal stabilization, and the linear-normal formula (2.4).  It also
uses `f=U^2-U-1` through depth six to ensure the identities survive genuine
residue mixing in the global monic model.
