# Inverse displacement and generalized Christoffel--Darboux audit

Date: 2026-11-28

## 0. Verdict

The parity displacement bound from the centered generating kernel can be
improved from `4s` to `2s`.  The inverse-displacement theorem of
Kailath--Kung--Morf then gives an exact representation of each signed
reflection pairing by at most `2s` convolutional boundary channels.

This is a genuine generalized Christoffel--Darboux/Gohberg--Semencul formula,
valid for every `s`.  It does not yet prove a lower bound: the inverse
displacement is indefinite, so the channel decomposition contains intrinsic
signed cancellation.

The suggested eventual positivity of the orthogonal increments is supported
by exact finite data but remains open.  For `3<=s<=10`, every tested endpoint
derivative `pi_k^(s-1)(s-1)` is positive; all negative increments come from
the exterior value `pi_k(s)`.  Existing Sobolev zero-localization theorems do
not cover this pure finite jet array with both support size and derivative
order growing with `s`.

```text
PARITY_FORWARD_DISPLACEMENT_RANK_AT_MOST_2S:        PROVED
INVERSE_DISPLACEMENT_RANK_AT_MOST_2S:               PROVED
GENERALIZED_CD_CONCOMITANTS_AT_MOST_2S:             PROVED
INVERSE_DISPLACEMENT_POSITIVE_SEMIDEFINITE:         FALSE
CONCOMITANT_TERMWISE_POSITIVITY:                     FALSE_AS_FORMAL_CONSEQUENCE
ENDPOINT_DERIVATIVE_POSITIVE_S3_TO_S10:              EXACT_VERIFIED
EVENTUAL_INCREMENT_POSITIVITY_S3_TO_S10:             EXACT_VERIFIED_FINITE
EVENTUAL_INCREMENT_POSITIVITY_ALL_S:                OPEN
TAIL_SINGLE_TERM_DOMINATION_ALL_S:                  OPEN
SIGNED_CD_EXPONENTIAL_LOWER_BOUND:                  OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Sharpening the parity displacement rank

Use the centered divided-power basis

```text
p_h(x)=(x-(s-1)/2)^h/h!,       0<=h<m=floor(s^2/2).
```

The preceding audit proved that its Gram series is

```text
F_s(z,w)=C_s(z+w)R_s(zw),
C_s(u)=sum_(j=0)^(s-1) exp((j-(s-1)/2)u),
R_s(v)=sum_(r=0)^(s-1)v^r.                          (1.1)
```

Let `Z` be the lower degree shift and let

```text
H_(h,k)=mu_(h+k)/(h!k!),
mu_l=sum_j (j-(s-1)/2)^l.
```

Writing

```text
P=H+ZHZ^t,
```

coefficient comparison in `(1-(zw)^2)F_s` gives

```text
G-Z^2G(Z^t)^2=P-Z^sP(Z^t)^s.                       (1.2)
```

The centered nodes occur in opposite pairs, with a central zero when `s` is
odd.  Thus the even rows of the feature matrix

```text
V_(h,j)=(j-(s-1)/2)^h/h!
```

have rank at most `ceil(s/2)`, while the odd rows have rank at most
`floor(s/2)`.  On either parity, `P` is the Gram matrix of the corresponding
rows of `[V,ZV]`; its two parts use opposite row parity.  Therefore

```text
rank(P restricted to either parity)
 <=ceil(s/2)+floor(s/2)=s.                          (1.3)
```

Let `B_epsilon` be one parity block and let `S` be its lower shift.  Restricting
(1.2) gives a difference of two matrices of rank at most `s`, even when the
shift `Z^s` exchanges the two parities.  Hence, for every `s`,

```text
rank(B_epsilon-S B_epsilon S^t)<=2s.                (1.4)
```

This improves the earlier coarse `4s` bound.  The bound becomes nontrivial
once the block dimension, about `s^2/4`, exceeds `2s`.

## 2. Inverse displacement has the same rank

For an invertible matrix `B`, define the two Stein displacements

```text
Delta_+(B)=B-SBS^t,
Delta_-(B^-1)=B^-1-S^tB^-1S.                       (2.1)
```

Kailath, Kung, and Morf proved

```text
rank Delta_-(B^-1)=rank Delta_+(B).                 (2.2)
```

For completeness, the rank argument is short.  Right multiplication by `B`
does not change rank, so

```text
rank Delta_-(B^-1)
 =rank(I-S^tB^-1SB).
```

The identity `rank(I-AB)=rank(I-BA)` turns this into

```text
rank(I-SBS^tB^-1)
 =rank((B-SBS^t)B^-1)
 =rank Delta_+(B).                                  (2.3)
```

Combining (1.4) and (2.2),

```text
r_epsilon:=rank(B_epsilon^-1-S^tB_epsilon^-1S)<=2s. (2.4)
```

No asymptotics or finite experiment enters this conclusion.

## 3. Exact generalized CD formula

Take any rank factorization

```text
B_epsilon^-1-S^tB_epsilon^-1S
 =sum_(alpha=1)^r x_alpha y_alpha^t,       r<=2s.   (3.1)
```

Since `S` is nilpotent, telescoping gives the exact inverse reconstruction

```text
B_epsilon^-1
 =sum_(k=0)^(n-1)(S^t)^k
    [sum_alpha x_alpha y_alpha^t]S^k.               (3.2)
```

Let `d_epsilon,e_epsilon` be the paired endpoint derivative and exterior
evaluation vectors.  Their generating series are respectively

```text
z^(s-1)(exp(az) +/- (-1)^(s-1)exp(-az)),
exp(dz) +/- exp(-dz),
a=(s-1)/2,       d=(s+1)/2.                         (3.3)
```

Substitution in (3.2) yields

```text
W_s^epsilon=d_epsilon^t B_epsilon^-1 e_epsilon
 =sum_(alpha=1)^r C_alpha(d_epsilon,e_epsilon),     (3.4)

C_alpha(d,e)
 =sum_(k=0)^(n-1)
    [d^t(S^t)^k x_alpha][y_alpha^tS^k e],
r<=2s.                                               (3.5)
```

Each `C_alpha` is one finite cross-correlation/convolutional concomitant.
Equations (3.4)-(3.5) are the requested finite generalized
Christoffel--Darboux formula.  They are also the lower-times-upper triangular
Toeplitz reconstruction usually called a generalized Gohberg--Semencul
representation.

The factorization (3.1) is not unique, but the total (3.4) is.  Thus a proof
based on the sign of an arbitrarily chosen channel would not be invariant;
one needs either a canonical factorization or an estimate stable under
changes of generators.

## 4. Why the formula does not yet give positivity

If the inverse displacement in (3.1) were positive semidefinite, it could be
factored with `y_alpha=x_alpha` and positive coefficients.  Even that would
not automatically make each cross-concomitant in (3.5) positive for two
different target vectors, but it would supply a useful common cone.

This premise is false.  Exact arithmetic finds negative diagonal entries in

```text
B_epsilon^-1-S^tB_epsilon^-1S                       (4.1)
```

in both parity blocks for every `4<=s<=9` checked.  A negative diagonal entry
is already an exact certificate that (4.1) is not positive semidefinite.  This
finite fact does not prove indefiniteness for every `s`; it does prove that
positive inverse displacement is not an all-`s` formal consequence of
(1.1)-(1.4).

The earlier exact negative minors at `s=5` similarly exclude classical total
positivity as a substitute.  Therefore the `2s` channels must be paired,
grouped, or estimated by additional analytic information.  Global
Cauchy--Schwarz on (3.4) simply reintroduces the already excessive exterior
Christoffel factor.

## 5. Orthogonal-increment sign audit

Let `pi_k` be the monic degree-`k` polynomial for the discrete Sobolev inner
product and `h_k=||pi_k||_S^2`.  The exact cutoff increment is

```text
Delta_k=pi_k(s) pi_k^(s-1)(s-1)/h_k.                (5.1)
```

The exact finite sign strings below begin at `k=s-1` and end at
`k=floor(s^2/2)-1`:

```text
s=3:  ++
s=4:  +++++
s=5:  ++-+++++
s=6:  +-+++++++++++
s=7:  --++---+-+++++++++
s=8:  -++--+++-+-++++++++++++++
s=9:  ++--++++++++++++++++++++++++++++
s=10: +--+++--++++++-----++++++++++++++++++++++
```

The last negative degrees are respectively

```text
none, none, 6, 6, 14, 17, 11, 27.                  (5.2)
```

For every entry in this table,

```text
pi_k^(s-1)(s-1)>0,                                 (5.3)
```

so the displayed sign is exactly the sign of `pi_k(s)`.  Statements
(5.2)-(5.3) are finite exact observations only.

The long-recurrence literature does not close this point.  A general Sobolev
system has a Hessenberg rather than a three-term recurrence.  For discrete
Sobolev perturbations, a symmetric multiplication recurrence is built using
an auxiliary polynomial vanishing to all prescribed multiplicities.  Here
that polynomial is

```text
Q_s(x)=product_(j=0)^(s-1)(x-j)^s,
deg Q_s=s^2.                                        (5.4)
```

Its recurrence width is comparable with the entire `s^2`-dimensional jet
space, so it cannot by itself prove positivity already at `k=C s`.

Likewise, published zero-localization results for sequentially ordered or
discrete Sobolev products assume an infinite base measure, fixed mass points
and derivative orders, or an order parameter fixed while the polynomial
degree tends to infinity.  None is uniform for the triangular regime in
which there are `s` nodes, derivatives through `s-1`, and
`k` ranges only up to about `s^2/2`.

## 6. What eventual positivity would and would not prove

Suppose one proves, for an absolute `C`,

```text
Delta_k>=0       for Cs<=k<floor(s^2/2).             (6.1)
```

Put `K=ceil(Cs)`.  Then

```text
w_s=w_(s,K)+sum_(k=K)^(floor(s^2/2)-1) Delta_k.     (6.2)
```

If `w_(s,K)>=0`, a lower bound for one tail term is enough.  If the early
partial sum is negative, positivity alone is insufficient; one needs the
quantitative domination

```text
sum_(k=K)^(floor(s^2/2)-1) Delta_k
 >=|w_(s,K)|+exp(-o(s^2)).                           (6.3)
```

Exact data include negative early partial sums (for example in the tested
`s=6` and `s=9` cases), although a later term dominates them there.  That
finite domination is not an all-`s` estimate.

Thus the minimum viable increment route has three parts:

1. prove `pi_k^(s-1)(s-1)>0` in the required range;
2. prove exterior positivity `pi_k(s)>0` for `k>=Cs`;
3. prove (6.3), or prove the stronger `w_(s,K)>=0` and one explicit tail-term
   lower bound.

The generalized CD route has the parallel minimum target:

> Find a canonical pairing of the at most `2s` concomitants in (3.4) whose
> grouped negative part is dominated by the grouped positive part with a
> residual at least `exp(-o(s^2))`.

Neither target is presently proved.

## 7. Literature boundary

The displacement-rank equality and triangular convolution representation are
from Kailath, Kung, and Morf,
[Displacement ranks of matrices and linear equations](https://doi.org/10.1016/0022-247X(79)90124-0),
J. Math. Anal. Appl. 68 (1979), 395--407.  Their Theorem 1 proves the inverse
rank transfer used in (2.2), and their Lemma 2 gives the lower/upper
triangular Toeplitz reconstruction behind (3.2).

Genin, Nesterov, and Van Dooren give a modern block formulation of the
same displacement reconstruction and identify its inverse-Hankel form with a
Christoffel--Darboux formula in
[Optimization over Positive Polynomial Matrices](https://perso.uclouvain.be/paul.vandooren/publications/GeninNV00.pdf).

For the Sobolev side, Van Buggenhout's
[On generating Sobolev orthogonal polynomials](https://doi.org/10.1007/s00211-023-01379-3)
explains the general Hessenberg long recurrence.  Ariznabarreta, Mañas, and
Tempesta,
[Sobolev orthogonal polynomials, Gauss--Borel factorization and perturbations](https://doi.org/10.1007/s13324-024-00883-5),
show that the standard two-polynomial Bezout/CD formula is generally absent
without a three-term recurrence and construct the high-degree auxiliary
polynomial for discrete Sobolev parts.  These sources justify the algebraic
framework but do not provide (6.1) or an exponential signed lower bound in
the present growing regime.

## 8. Reproduction

Run the low-memory default through `s=8`:

```powershell
python computations/check_t4_h3_inverse_displacement_cd_audit.py
```

For the more expensive sign strings through `s=10`:

```powershell
python computations/check_t4_h3_inverse_displacement_cd_audit.py --extended
```

The checker uses exact rational arithmetic.  It verifies the forward/inverse
displacement-rank equality and `2s` bound for `3<=s<=9`, reconstructs every
inverse by nilpotent telescoping, constructs an exact rank factorization and
checks (3.4)-(3.5), certifies finite inverse-displacement non-positivity, and
reproduces the finite increment sign strings.  It does not assert either open
all-`s` positivity statement.
