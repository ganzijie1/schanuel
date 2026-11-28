# T4: fixed relation does not imply a one-copy prime exponent

## 1. A fixed-prime counterexample

Let

```text
S=Z[Y],             p_rel=(Y-q)
```

for a fixed rational prime `q`, with the ordinary degree filtration.  The
relation ideal is prime and fixed.  Its initial ideal is `(Y)`, so the
associated graded quotient is simply `Z`; there is no growing graded
regularity or projective-support defect.

In the filtered quotient, however,

```text
Y=q,                Y^a=q^a.                          (1)
```

Therefore the normalized coordinate endpoint `Y^a` maps to the constant
certificate line by

```text
Z --q^a--> Z,       coker=Z/q^a Z.                    (2)
```

Its exponent is `q^a`, not `q`.  This is a lower-filtered extension invisible
in the clean associated graded model.  Since (2) already lies on the
rank-one constant line, neither taking an exponent instead of an order nor
cancelling a common Hilbert-rank bulk removes it.

Thus a fixed relation prime and a fixed localization integer `D_p` do not
imply that the full lifted endpoint is annihilated by one copy of `D_p`.

## 2. Correct general bound

If the relation lift has additive depth `a` and every extension step is
killed by `D_p`, the unconditional extension estimate is

```text
exp(E_rel) divides D_p^(a+O_p(1)),
log exp(E_rel)=O_p(A).                                (3)
```

This is sharp in the model (1)--(2).  It is still a boundary-width cost, not
a Hilbert-rank cost.  Since Roy's parameters have `t_0<u`, (3) remains
subcritical.

Here is the exact general argument.  Give the integral relation endpoint
`E_rel` its additive filtration.  The localized strictness calculation says
that every nonzero `E_infinity` subquotient of the associated spectral
sequence is killed by `D_p`; enlarge `D_p` once to include the finitely many
fixed resolution denominators.  If the filtration has `L` nonzero steps,
then repeated use of

```text
D_p F_i H(E_rel) subset F_(i-1) H(E_rel)
```

gives

```text
D_p^L H(E_rel)=0.                                    (3a)
```

The Tor/window calculation bounds

```text
L<=ell*(a-1)+beta_p+O_p(1).                          (3b)
```

Thus (3) follows without choosing an integral perturbation homotopy and
without multiplying by the rank of any graded strand.

The global endpoint ledger should therefore distinguish

```text
coefficient content and Euler selector: one-copy exponents proved,
relation lower-filtered extensions:    O_p(A) in general,
window width:                           O(ell*A)+beta_p.                 (4)
```

## 3. Exact extra condition for one-copy relation cost

One copy of `D_p` is valid only under an additional integral splitting
condition.  Equivalent usable formulations are:

1. the `D_p`-primary relation endpoint filtration splits over every DVR;
2. its Bockstein maps between consecutive additive graded pieces vanish;
3. the full lifted endpoint, not merely each associated graded piece, is
   annihilated by `D_p`;
4. a based chain lift through `C_rel` has cokernel killed by `D_p` before
   taking the adjacent certificate quotient.

Without one of these conditions, successive `D_p`-killed graded pieces can
form a cyclic module of exponent `D_p^a`, exactly as in (2).

## 4. Consequence for the T4 target

The coefficient-chart globalization, Euler exponent `b!`, infinite-window
Spencer contraction, and four-face truncation formula remain valid.  The
primitive integral adjacent theorem has two versions:

```text
general fixed relation:  log finite endpoint
                         <=log g_a+log(b!)+O_p(A)+fixed costs;

split relation endpoint: <=log g_a+log(b!)+log D_p+fixed costs.           (5)
```

The first is the correct arbitrary-prime target.  The second is a stronger
conditional refinement.  Neither has a multiplier proportional to the
Hilbert function of the relation variety.
