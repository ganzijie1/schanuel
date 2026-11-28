# Central-binomial target for the corner extrapolation weight

Date: 2026-11-28

## 0. Verdict

The explicit candidate

```text
w_s >= 1/binom(s,floor(s/2))                         (0.1)
```

has now been verified by exact rational arithmetic for `2<=s<=14`.  A
strictly stronger pair of reflection-block inequalities is verified for
`3<=s<=14`.  Neither statement is proved for all `s`.

If (0.1) holds for all sufficiently large `s`, then immediately

```text
0<=log(1/w_s)<=log binom(s,floor(s/2))<=s log 2,
log(1/w_s)=o(s^2).                                  (0.2)
```

Thus (0.1) is a sufficient analytic replacement for the still-open modular
non-cancellation problem of the corner phase.  The present work proves two
all-`s` structural lemmas--a controllability-Gramian normal form and an
orthogonal-polynomial increment formula--but the sign/dominance estimate
needed to deduce (0.1) remains open.

```text
CENTRAL_BINOMIAL_LOWER_BOUND_S2_TO_S14:             EXACT_VERIFIED
REFLECTION_BLOCK_LOWER_BOUNDS_S3_TO_S14:            EXACT_VERIFIED
CONTROLLABILITY_GRAMIAN_NORMAL_FORM:                PROVED
SOBOLEV_ORTHOGONAL_INCREMENT_FORMULA:               PROVED
CENTRAL_BINOMIAL_LOWER_BOUND_ALL_S:                  OPEN
LOG_RECIPROCAL_WEIGHT_o_S2:                         OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Shift-system normal form

Put `m=floor(s^2/2)` and rescale monomial row `h` by `1/h!`.  This invertible
row operation does not change

```text
w_s=a_s^t(A_sA_s^t)^(-1)b_s.
```

The normalized matrix is

```text
Abar(h;(j,r))=j^(h-r)/(h-r)!       (h>=r),           (1.1)
```

and zero for `h<r`.  Define the truncated translation semigroup

```text
T(t)(h,r)=t^(h-r)/(h-r)!,
B=[e_0 ... e_(s-1)].
```

Then, exactly,

```text
Abar=[B,T(1)B,...,T(s-1)B],
Gbar=Abar Abar^t
    =sum_(j=0)^(s-1) T(j)BB^tT(j)^t,                (1.2)

bbar=T(s)e_0,
abar=T(s-1)e_(s-1),
w_s=abar^t Gbar^(-1)bbar.                           (1.3)
```

Hence `Gbar` is the finite-horizon controllability Gramian of a unipotent
translation system with the first `s` Taylor coordinates controlled, and
`w_s` is the final-time highest-channel component of its minimum-energy
control.  This is an exact all-`s` identity.  Positivity of the semigroup
entries alone does not imply positivity of the inverse-Gramian cross term.

## 2. Exact reflection splitting

Let `R f(x)=f(s-1-x)` and `r=s-1`.  Write `D_R f=f^(r)(s-1)`,
`D_L f=f^(r)(0)`, `E_R f=f(s)`, and `E_L f=f(-1)`.  Define

```text
D_+=D_R+(-1)^r D_L,       E_+=E_R+E_L,
D_-=D_R-(-1)^r D_L,       E_-=E_R-E_L.              (2.1)
```

The discrete Sobolev inner product is reflection invariant.  `D_+,E_+`
belong to the even block and `D_-,E_-` to the odd block.  If `K_+` and `K_-`
are the two block Riesz kernels, set

```text
W_s^+=<D_+,E_+>_(K_+),
W_s^-=<D_-,E_->_(K_-).
```

Orthogonality of the blocks gives the exact identity

```text
w_s=(W_s^+ + W_s^-)/4.                             (2.2)
```

If `w_L=D_L^t G^(-1)E_R`, quantities directly computed without constructing
the block bases are

```text
W_s^+/2=w_s+(-1)^r w_L,
W_s^-/2=w_s-(-1)^r w_L.                            (2.3)
```

Exact arithmetic gives the stronger finite statement

```text
W_s^+/2 >= 1/binom(s,floor(s/2)),
W_s^-/2 >= 1/binom(s,floor(s/2))                    (2.4)
```

for every `3<=s<=14`.  Equation (2.2) shows that (2.4) implies (0.1).
This is finite evidence only.  It suggests proving two scalar exterior
kernel inequalities after halving the dimension, rather than estimating a
cancellation between parity sectors.

## 3. Sobolev orthogonal-polynomial increment lemma

For fixed `s`, let `w_(s,m)` be the corner weight on polynomials of degree
`<m`.  Let `pi_m` be the monic degree-`m` polynomial orthogonal to all lower
degrees for

```text
<p,q>_S=sum_(j=0)^(s-1) sum_(r=0)^(s-1)
          p^(r)(j)q^(r)(j),
h_m=<pi_m,pi_m>_S.
```

Rank-one Gram--Schmidt enlargement gives the exact all-`s`, all-`m<s^2`
identity

```text
w_(s,m+1)-w_(s,m)
 =pi_m(s) pi_m^(s-1)(s-1)/h_m.                     (3.1)
```

Proof: the new row of the jet matrix is the jet vector of `x^m`.  Removing
its orthogonal projection onto the old row space gives exactly the jet
vector of `pi_m`; the standard minimum-norm solution update is its endpoint
residual times this normalized residual vector.  Taking the corner
coordinate yields (3.1).

Since `w_(s,s-1)=0`, the active weight is the signed partial sum

```text
w_s=sum_(k=s-1)^(floor(s^2/2)-1)
       pi_k(s)pi_k^(s-1)(s-1)/h_k.                 (3.2)
```

The summands are not all positive.  Exact scans already find negative
increments and negative intermediate weights, for example `w_(6,7)<0`.
Therefore (3.2) is a rigorous reduction but not a termwise positivity proof.
A valid proof needs tail dominance, a sign-reversing pairing, or a
Christoffel--Darboux boundary identity specialized to the half-quadratic
upper limit.

## 4. Exact finite data

Let `C_s=binom(s,floor(s/2))`.  The following are rounded displays of exact
rationals.

| `s` | `C_s w_s` | `C_s W_s^+/2` | `C_s W_s^-/2` |
|---:|---:|---:|---:|
| 2 | 1.200000 | 0.000000 | 2.400000 |
| 3 | 2.058651 | 1.935484 | 2.181818 |
| 4 | 2.615187 | 1.857197 | 3.373177 |
| 5 | 1.733199 | 1.529409 | 1.936991 |
| 6 | 2.337442 | 2.090795 | 2.584088 |
| 7 | 1.850636 | 1.377706 | 2.323567 |
| 8 | 2.441633 | 1.780475 | 3.102790 |
| 9 | 1.576596 | 1.098451 | 2.054742 |
| 10 | 1.647428 | 1.436505 | 1.858351 |
| 11 | 1.301837 | 1.086524 | 1.517151 |
| 12 | 1.514333 | 1.375185 | 1.653481 |
| 13 | 1.406713 | 1.263651 | 1.549775 |
| 14 | 1.712353 | 1.488842 | 1.935864 |

No monotonicity is visible or claimed.  The even block is closer to the
candidate boundary on the tested range and is therefore the sharper proof
target.

## 5. Remaining theorem

The following statement is sufficient and cleanly separated from all
finite evidence:

> **Open half-horizon kernel lemma.** For `s>=3`, at
> `m=floor(s^2/2)`, each reflection block satisfies
> `W_s^+>=2/C_s` and `W_s^->=2/C_s`.

It cannot follow merely from positive definiteness, entrywise positivity of
`T(t)`, or ordinary confluent total positivity: inverse-Gramian cross terms
need not preserve the positive cone, and the unblocked confluent matrix has
an unreorientable minor-sign cycle.  A proof must exploit the simultaneous
features of reflection, half horizon, and the translation semigroup.

If only the weaker conclusion `w_s>=exp(-o(s^2))` can be proved, that already
suffices for (0.2); the central-binomial form is a concrete stronger target,
not a required final constant.

## 6. Reproduction

Run the low-memory default verification through `s=12`:

```powershell
python computations/check_t4_h3_corner_weight_central_binomial.py
```

To repeat the more expensive exact checks at `s=13,14`, run:

```powershell
python computations/check_t4_h3_corner_weight_central_binomial.py --extended
```

The checker also verifies the shift-system normal form and the exact
orthogonal increment identity on representative small sizes.
