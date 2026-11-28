# T2 target-subspace metric and endpoint Feshbach audit

Date: 2026-11-25

## 1. Status

This note sharpens the remaining T2 statement in
`T2-LIFTED-GRAM-LEVERAGE.md`.  It proves the normalized metric lift for
`A=1`, incorporates the finite-jet translation boundary identity, and
identifies the exact relative endpoint complex needed for general `A`.

It does **not** prove the general right-inverse estimate.  In particular,
the associated-graded Pade rank theorem does not by itself bound the inverse
of the endpoint compatibility map.

## 2. Three norms that must not be conflated

Write the normalized boundary equation as

```text
 H y=T e,                                               (1)
```

where `H=B_q(widehat R)` after deleting its identically zero derivative-zero
rows, `e` is a constant target, and `T e` is its formal-inverse tail.  Let
`Q` be the barycentric/derivative weight from (48) of the main T2 report.
There are three different quantitative questions:

```text
 (i)  inf_(Hy=t)||y||_Q / ||t||_Q,       t in im T;
 (ii) inf_(Hy=Te)||y||_Q / ||e||_Q;
 (iii) a single linear lift X with HX=T and ||X||_(Q<-Q) bounded.       (2)
```

The final auxiliary construction needs (iii).  A bound for (i) is stronger
in directions where `T` is small and is not interchangeable with (iii).
For a fixed metric, the Moore--Penrose construction on `im T` gives the
least possible norm in (i), while `H_Q^+T_Q` gives a canonical candidate
for (iii).  This distinction matters numerically already at `A=2`.

## 3. Complete normalized lift for `A=1`

Here `q=0`.  The only boundary equation is

```text
 widehat R_1 y_0=p_1.
```

The exact identities from the main T2 report give

```text
 widehat R_1=L,             p_1=P_1e=-F_1e=-LCe.
```

Therefore

```text
 y_0=-Ce                                                   (3)
```

is a linear solution for every constant target.  No pseudoinverse or rank
argument is used.

It remains to bound (3) in the literal norm.  The coherent block formula is

```text
 C_(jJ)=(C_0)_(jJ) Tau_(j-J).
```

After barycentric conjugation, the off-diagonal scalar entries are

```text
 (w_j/w_J)(C_0)_(jJ)=x_j/(x_j-x_J),
```

and the diagonal is the corresponding sum over `J!=j`.  For geometric
nodes `x_j=2^j`, both row and column absolute sums are `O(B+1)` by splitting
the indices at `j` and summing the geometric tail.  In derivative weight
`(B+1)^r`, every `Tau_(j-J)` has norm at most a fixed constant when `A=1`
(the general bound is `sqrt(A+1)2^A`).  Consequently

```text
 log ||Q C Q^(-1)||_2=O(log(B+1)),                       (4)
```

which proves the requested normalized target-to-lift estimate for `A=1`.

## 4. Exact endpoint localization for general `A`

Put

```text
 mathcal T=diag(Tau_0,...,Tau_B),
 Cbar=mathcal T^(-1) C mathcal T=C_0 tensor I.
```

In these coordinates the finite raising operator is

```text
 Lambda_j=Tau_j^(-1)L Tau_j
         =L-jI+u_j e_A^T.                               (5)
```

The last term has rank one, reads only the top jet, and has weighted norm
at most `(B+1)2^(A+1)`.  Moreover

```text
 Lambda_j^s-(L-jI)^s
```

has rank at most `s` and reads only the top `s` jets.  Thus every difference
between the full finite-horizon selector and its moving-mode bulk factors
through explicit top-jet endpoint bands.  This is a genuine reduction of
the filtered spill: the extension is a boundary complex, not an arbitrary
lower-triangular perturbation.

## 5. Why ordinary Woodbury does not close T2

Let `A_full` be the finite-horizon convolution operator and `A_bulk` the
operator obtained from (5) by deleting `u_j e_A^T`.  Collecting the power
differences gives an exact factorization

```text
 A_full=A_bulk+U_end V_end,                             (6)
```

where `V_end` reads top endpoint bands.  However, `A_bulk` is not onto the
constant-target space in general.  Exact computations give failure at

```text
 (A,B,q)=(3,1,1), (3,2,1), (4,1,2),                    (7)
```

while `A_full` solves every constant target in the same cases.  Therefore a
right inverse `R_0` with `A_bulk R_0=I` does not exist on the required target
space, and the usual rectangular Woodbury formula cannot be applied.

The correct object is relative.  Choose a full-row-rank matrix `W` whose
rows span `ker(A_bulk^T)`.  Then the first endpoint equation is the explicit
compatibility system

```text
 W U_end z=W target.                                    (8)
```

After solving (8), solve the remaining component in `im A_bulk`; the
residual endpoint variables are governed by the Schur/Feshbach map on
`ker(WU_end)`.  Different choices of `W,U_end,V_end` change coordinates but
not this two-stage complex.

Thus the missing theorem is precisely:

```text
 (a) a balanced right inverse for WU_end on constant-target data;
 (b) a balanced inverse for the residual endpoint Schur map;
 (c) total logarithmic norm O(A log(A+1)+A log(B+1)).      (9)
```

The endpoint lemma bounds every individual arrow in this complex by
`O(A+log(B+1))`; it does not bound the inverse in (9).  Repeating a generic
Neumann or Woodbury estimate would pay once per endpoint layer and can lose
`O(A^2)`.  A valid proof must use the divided-power/binomial structure to
amortize those layers, presumably through a Popov or endpoint homotopy.

### First exact compatibility profiles

`computations/t2_endpoint_feshbach_profile.py` constructs `W`, `W U_end`,
and `W target` exactly over `Q`.  The first bounded profiles are:

| `(A,B,q)` | bulk cokernel | `rank(WU_end)` | `rank(W target)` |
|---|---:|---:|---:|
| `(1,1,0)` | 1 | 0 | 0 |
| `(1,2,0)` | 1 | 0 | 0 |
| `(2,1,1)` | 3 | 0 | 0 |
| `(2,2,1)` | 3 | 0 | 0 |
| `(3,1,1)` | 9 | 3 | 2 |
| `(3,2,1)` | 12 | 6 | 5 |
| `(3,3,1)` | 16 | 10 | 9 |

Thus `A=3` is the first genuine compatibility layer.  The first three
values initially suggested

```text
 rank(WU_end)=binom(B+2,2),
 rank(W target)=binom(B+2,2)-1.                       (9a)
```

Formula (9a) is **not** the general pattern.  A later modular scan through
`B=12` finds the transition

```text
 rank(WU_end)=4B-2,       rank(W target)=4B-3,   B>=2, (evidence). (9b)
```

This correction is forced by structure: four top-jet channels already span
the compatibility image, so its rank is at most `4(B+1)`.  The binomial
formula cannot persist.  The exact computations through `B=3` and modular
computations through `B=12` both verify that every projected constant target
lies in the compatibility image.  Section 6 of
`T2-A3-ENDPOINT-COMPATIBILITY.md` records the refined falling-factorial
basis and the precise unproved determinant behind (9b).

## 6. Exact `A=2` metric evidence

For `A=2,q=1`, the lowest target `(j,r)=(0,0)` was audited over `Q`.  For
each `B`, independent equations were selected exactly, and the minimum of
the weighted Euclidean norm was computed from

```text
 ||y_min||_Q^2=t^T(H Q^(-2) H^T)^(-1)t.               (10)
```

After division by `||e_(0,0)||_Q`, the exact rational values have logarithms

| `B` | `log minimum relative norm` |
|---:|---:|
| 1 | 2.7747510625 |
| 2 | 6.8549525544 |
| 3 | 9.8345865506 |
| 4 | 12.4308849936 |
| 5 | 13.7246226803 |
| 6 | 16.2002341321 |
| 7 | 17.6999666308 |
| 8 | 19.1383411832 |

These are exact rational Gram calculations followed only by numerical
evaluation of the final logarithm.  They prove solvability and rule out any
argument claiming that coefficient upper bounds alone make the inverse
small.  They do **not** disprove an asymptotic big-O estimate: a finite table
cannot do that.  Their role is to identify endpoint cancellation as a real
conditioning problem, not a formal rank issue.

`computations/t2_a2_exact_balanced_min_norm.py` reproduces the bounded exact
calculation.  `computations/t2_target_subspace_metric_scan.py` separately
reports (i), (ii), and (iii) from Section 2 on a small grid; it is numerical
and is used only as a diagnostic.

## 7. Methodological asset

The reusable pattern is a **relative low-rank perturbation audit**:

1. conjugate to an infinite/graded bulk normal form;
2. express finite-section failure through endpoint read/write maps;
3. test whether the bulk is actually onto before invoking Woodbury;
4. if not, pass first to the bulk cokernel and solve compatibility there;
5. use the same endpoint Schur complex for rank, archimedean norm, and Smith
   saturation ledgers.

For the Schanuel toolchain, T2 is therefore closed at `A=1` and reduced for
general `A` to the explicit compatibility/Schur inverse (9).  No general
T2 or Schanuel conclusion follows yet.
