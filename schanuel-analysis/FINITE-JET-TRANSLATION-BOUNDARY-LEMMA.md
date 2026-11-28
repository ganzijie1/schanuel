# Finite-jet translation boundary lemma

Date: 2026-11-25

## 1. Exact identity

Let `P_A=Q[t]_(<=A)`.  In the coefficient basis `1,t,...,t^A`, let

```text
(L p)(t)=pi_A(t p(t)),
(Tau_a p)(t)=p(t+a),
```

where `pi_A` deletes the coefficient of `t^(A+1)`.  Thus

```text
(Tau_a)_(r,d)=binom(d,r)a^(d-r),
L_(r,r-1)=1.
```

Put `e_A^T p=p_A`, the highest coefficient functional, and define

```text
(u_a)_r=(-1)^(A-r) binom(A+1,r)a^(A+1-r),  0<=r<=A.
```

Then, for every commutative coefficient ring and every `a`,

```text
Tau_a^(-1) L Tau_a = L-aI+u_a e_A^T.                 (1)
```

In particular, the failure of finite translation to conjugate truncated
multiplication exactly is rank at most one and is supported on the top input
jet.

More generally, for every `s>=1`,

```text
rank(Tau_a^(-1)L^s Tau_a-(L-aI)^s)<=s,              (2)
```

and this difference factors through the top `s` input coefficients
`p_(A-s+1),...,p_A` (with the evident truncation when `s>A+1`).

### Balanced size of the rank-one anomaly

Give coefficient `r` weight `c^r`, where `c=B+1`, and take
`0<=a<=B`.  The induced weighted `l1` norm of the rank-one term in (1) is

```text
sum_(r=0)^A c^(r-A)|(u_a)_r|
 =c((1+a/c)^(A+1)-1)
 <=c 2^(A+1).                                         (3)
```

Thus one endpoint correction costs only `O(A+log(B+1))` logarithmic height
in the same derivative scaling used by the T2 balanced metric.  The remaining
metric problem is global cancellation of a path of such corrections; no
single translation boundary carries an `AB` or `AB^2` loss.

## 2. Proof

Write `p(t)=sum_(d=0)^A p_d t^d`.  Since the leading coefficient is invariant
under translation,

```text
L Tau_a p=t p(t+a)-p_A t^(A+1).
```

Applying `Tau_(-a)` gives

```text
Tau_a^(-1)L Tau_a p=(t-a)p(t)-p_A(t-a)^(A+1).
```

On the other hand,

```text
(L-aI)p=(t-a)p(t)-p_A t^(A+1).
```

Subtracting leaves

```text
p_A(t^(A+1)-(t-a)^(A+1))=p_A sum_(r=0)^A (u_a)_r t^r,
```

which is (1).

For (2), put `M=L-aI` and `E=u_a e_A^T`, so (1) is
`Tau_a^(-1)L Tau_a=M+E`.  The noncommutative power-difference identity

```text
(M+E)^s-M^s=sum_(i=0)^(s-1)(M+E)^i E M^(s-1-i)
```

expresses the difference as a sum of `s` rank-one maps.  Moreover
`e_A^T M^k` is supported on the last `k+1` coefficient positions, proving
the endpoint-support assertion.

## 3. Consequence for the two-window Weyl pair

The exact central-fiber calculation in `T2-LIFTED-GRAM-LEVERAGE.md` gives

```text
C=mathcal T(C_0 tensor I)mathcal T^(-1),
mathcal T=diag(Tau_0,...,Tau_B).
```

It is therefore incorrect to claim that the full pair `(L,C)` is a constant
conjugate of its associated graded: `mathcal T` does not commute with `L`.
Equations (1)--(2), however, show that the degree-`s` conjugation defect
factors through the direct sum of the top `s` coefficient bands.  Hence the
filtered extension obstruction is an endpoint problem, not an arbitrary
collection of off-diagonal blocks.

A sufficient T1 lifting theorem can now be stated more sharply:

```text
construct the graded Pade solution so that the accumulated top-input
functionals e_A^T vanish, or cancel their images u_j by a coupled endpoint
homotopy, without increasing the multiplier horizon beyond floor(A/2).
```

This lemma does not prove that such cancellation exists.  It rules out the
false commuting-conjugation shortcut and replaces the previous unrestricted
spill description by an explicit rank-one boundary operator.

## 4. Methodological transfer

The identity is a finite-section version of a Weyl conjugation law.  On the
untruncated polynomial module translation exactly sends multiplication by
`t` to multiplication by `t-a`; finite truncation creates one boundary
functional.  This is the appropriate paradigm for the present T1/T3
problems: first prove an exact infinite or graded identity, then isolate the
finite-window anomaly as a low-rank endpoint complex rather than bound every
off-diagonal entry separately.

`computations/finite_jet_translation_boundary.py` verifies (1) symbolically
for a bounded range.  The proof above is uniform; the script is a regression
check.
