# Round 26: exact `p=41` torsion-linking model

## Scope

This round computes the finite algebra proposed in Note 501:

\[
 [\tau_T(\beta,\alpha)]
   =[\beta T^{-1}\alpha]\in\mathbf Q_{41}/\mathbf Z_{41}.       \tag{1.1}
\]

It uses the exact Note 500 factorization `C=PDB`, with

\[
 T\in\{B,C,j=PD\}.
\]

This is a torsion-linking proxy on finite free `Z_(41)` lattices.  No vector
in this computation is asserted to be an exponential-motive normal
function, and no complex realization as `c dot H` is constructed.

## 1. Basis invariance

If `T'=UTV`, `alpha'=U alpha`, and `beta'=beta V`, where `U,V` are integral
unimodular changes of target and source bases, then

\[
 \beta'(T')^{-1}\alpha'
 =\beta V V^{-1}T^{-1}U^{-1}U\alpha
 =\beta T^{-1}\alpha.                                          \tag{1.2}
\]

Replacing `alpha` by `alpha+Ta` or `beta` by `beta+bT` changes (1.1) by an
integral scalar.  Hence the class depends only on the two torsion cokernel
classes.  The displayed standard-basis matrices below are coordinate
representatives of this invariant perfect linking pairing.

For a nonzero scalar `tau`, put `a=max(0,-v_41(tau))`.  Its class has order
`41^a`, and `a` is called its first nonzero divided page here.  The
double-border numerator is

\[
 N_T=\beta\operatorname{adj}(T)\alpha,
 \qquad v_{41}(N_T)=v_{41}(\det T)+v_{41}(\tau).                \tag{1.3}
\]

Thus `v(N_T)=0` restores a unit pivot, while positive `v(N_T)` leaves a
nonunit double-border determinant.

## 2. Complete basis-pairing matrices

Each character in the following 24 by 24 patterns is the exponent `a` of
the order `41^a` of `[e_i^T T^{-1}e_j]`.  The checker prints every row and
verifies every entry exactly using the rational inverse.

For `B`, 23 rows are all `1`; row 6 (zero based) is all `0`:

```text
111111111111111111111111  (rows 0--5,7--23)
000000000000000000000000  (row 6)
```

Counts are `(order 1,41,41^2)=(24,552,0)`.  This is compatible with
`Smith(B)=(0^23,1)`; the zero row reflects the zero sixth coordinate of the
chosen primitive right-kernel representative.

For `C`, rows 0--5 and 7--23 are

```text
222211111111111111112222
```

and row 6 is

```text
111100000000000000001111
```

Counts are `(16,376,184)`, compatible with
`Smith(C)=(0^20,1^3,2)`.

For `j=PD`, rows 0--19 vanish.  The last four rows are

```text
100000000000000000001000
010000000000000000000100
001000000000000000000010
000100000000000000000001
```

Counts are `(568,8,0)`, compatible with `Smith(j)=(0^20,1^4)`.

## 3. Natural Round 21/22 borders

Fix `beta=r^T`, where `r` is the Round 21 primitive right-kernel row.  The
columns are the Round 21 left-kernel border `l`, the artificial alternating
column, the complete frequency-9 Tate column, and the packet anti/symmetric
trace columns `Bv`.

| `T` | `alpha` | `v(tau)` | order/page | `v(N_T)` | classification |
|---|---|---:|---:|---:|---|
| `B` | `l` | -1 | 1 | 0 | unit pivot |
| `B` | artificial alternating | 0 | none | 1 | zero linking class |
| `B` | complete Tate `m=9` | -1 | 1 | 0 | unit pivot |
| `B` | packet anti/symmetric `Bv` | 0 | none | 1 | exact old image |
| `C` | every listed column | -2 | 2 | 3 | later nonunit double border |
| `j` | `l` | -1 | 1 | 3 | later nonunit double border |
| `j` | artificial alternating, Tate `m=9` | 0 | none | 4 | zero for this pairing |
| `j` | packet anti/symmetric `Bv` | -1 | 1 | 3 | later nonunit double border |

For the packet trace columns the checker verifies more than scalar
vanishing: it computes `B^{-1}(Bv)=v` and checks every coordinate is
integral.  They are old-image split classes for `B`, exactly as Round 22
claimed.  Their nonzero classes for `C` or `j` measure the change of lattice;
they do not become external normal functions.

The complete Tate frequency `m=9` gives a unit pivot for `B`, agreeing with
Round 22.  The same coordinate vectors can show later nonunit pairings for
`C`; this is internal linking data and by itself has no exponential
interpretation.

## 4. The nonsplit `p^2` block and its deformation

The profiles

\[
 \operatorname{Smith}(C)=(0^{20},1^3,2),\quad
 \operatorname{Smith}(j)=(0^{20},1^4),\quad
 \operatorname{Smith}(B)=(0^{23},1)
\]

show that one comparison `p`-class and the residual `p`-class glue to a
single nonsplit `p^2` elementary divisor.  Its two-dimensional local normal
form, with the residual entry deformed to a parameter `mu`, is

\[
 A(\mu)=\begin{pmatrix}41&1\\0&\mu\end{pmatrix}.                \tag{4.1}
\]

Explicit unimodular row and column operations give

\[
 \begin{pmatrix}1&0\\\mu&-1\end{pmatrix}
 A(\mu)
 \begin{pmatrix}0&1\\1&-41\end{pmatrix}
 =\operatorname{diag}(1,41\mu).                                \tag{4.2}
\]

At `mu=41`, this is `diag(1,41^2)`, the observed exponent-two block, rather
than the split presentation `diag(41,41)`.  If `mu` becomes a unit, the block
still transmits one factor `41`.

This proves a formal **transmission lemma**: once a residual parameter
actually occupies the indicated quotient, the internal theta extension
passes it to `41*mu`.  It does not produce the missing map

\[
 \alpha_{\exp}:{\cal L}_{\exp}\longrightarrow
   \text{the residual quotient},                               \tag{4.3}
\]

nor prove that `mu` is the exponential residual `c dot H`.  Constructing
(4.3) integrally, with the required complex realization, remains precisely
the missing normal-function step in Note 501.

## Reproduction

```text
python ax-schanuel-route/check-q5-p41-torsion-linking.py
```

The checker reconstructs `C,B,j` from the exact level-five packet, inverts
all three matrices over `Q`, enumerates all 576 basis pairings for each map,
checks the natural borders, and verifies (4.2).  Runtime is about 45 seconds
on the current machine.
