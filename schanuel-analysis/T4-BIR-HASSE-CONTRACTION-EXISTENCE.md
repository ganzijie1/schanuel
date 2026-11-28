# T4 BIR--Hasse controlled-contraction existence

Date: 2026-11-26

## 1. Verdict

For the relation factor, the requested contraction exists from the stated
input: one fixed localization with a monic, `t`-saturated homogeneous
Groebner basis and an exact graded Schreyer resolution. The construction is
standard-monomial division followed by the Schreyer contracting homotopy.
On a shift-correct cumulative window of size `T`, one common multiplication
by `D^(L(T))`, with `L(T)=O_p(T)`, clears the contraction and normal-form
projection.

The correct Hasse extension is slightly more general than entrywise
differentiation. A standard-monomial contraction is linear over the
localized coefficient ring, not over the polynomial ring. It must therefore
be prolonged by the commutator derivation on Hom spaces induced by the Roy
connections. This connection-Hasse functor preserves the contraction and
introduces no new power of `D`.

This closes controlled-contraction existence for an arbitrary fixed monic
localized Rees/Schreyer **relation factor**. It does not prove that this
factor is the literal common summand of the complete production/four-face
endpoint, nor construct the integral BIR-7 consumer. Gate G remains partial
at those interfaces.

## 2. Monic division retract

Put `R=Z[1/D]`. Let `J` be a fixed homogeneous, `t`-saturated Rees ideal
with a monic Groebner basis over `R`, and let

```text
C_r -> ... -> C_1 -> C_0 -> Q -> 0                 (2.1)
```

be its fixed exact graded monic Schreyer resolution. Monic division gives a
direct `R`-module decomposition of `C_0` into the image of the first
differential and the standard-monomial section of `Q`. Schreyer division
does the same recursively in every higher module. The usual leading-term
descent therefore constructs graded `R`-linear maps

```text
i:Q->C_0,  pi:C_0->Q,  h_i:C_i->C_(i+1)
```

with

```text
pi i=id,
d h+h d=id-i pi.                                      (2.2)
```

The maps preserve total Rees grade with the declared source shifts. Hence
every cumulative shifted window is a subcomplex and (2.2) restricts to it.
The `t`-saturation hypothesis identifies its `H_0` with the actual localized
saturated filtered quotient, not merely a rational normal-form space.

## 3. Denominator, support and height theorem

Choose a positive comparison weight for all finitely many Groebner and
Schreyer reductions. For fixed relation data there are constants
`c_1,c_2,e_0` such that a cell in a window of radius `T` follows at most
`c_1 T+c_2` rewrite edges, and every edge loses at most `e_0` powers of `D`.
The resolution length is fixed. Thus one exponent

```text
L(T)<=c_p T+c'_p                                      (3.1)
```

simultaneously clears `h`, `i` and `pi` on the entire window. Set

```text
H_T=D^L h_T,     P_T=i_T pi_T.
```

Then, on the original integral based lattices,

```text
d H_T+H_T d=D^L(id-P_T).                              (3.2)
```

The estimate uses the longest reduction path, not the number of standard
monomials. Parallel branches share one common denominator. Since the number
of possible monomials is polynomial in `T` and each fixed rewrite has fixed
height,

```text
log ||D^L h_T||, log ||D^L P_T||=O_p(T+log r_T).      (3.3)
```

No Hilbert-rank determinant occurs.

## 4. Connection-Hasse functor

Let every finite based module carry its integral Roy connection `nabla_i`.
For an `R`-linear map `A:C_i->C_j`, define the Hom derivation

```text
Delta(A)=nabla_j A-A nabla_i,                         (4.1)
```

including the coefficient derivation when the coefficient ring is not
constant. It obeys

```text
Delta(AB)=Delta(A)B+A Delta(B).                       (4.2)
```

Define

```text
J_h^nabla(A)_(r,b)=binom(r,b) Delta^(r-b)(A),
0<=b<=r<=h.                                           (4.3)
```

The same binomial proof as for polynomial Hasse matrices gives

```text
J_h^nabla(AB)=J_h^nabla(A)J_h^nabla(B).              (4.4)
```

Applying (4.4) to (3.2) gives

```text
J_h(d)J_h(H_T)+J_h(H_T)J_h(d)
 =D^L(id-J_h(P_T)).                                   (4.5)
```

Because the connection matrices are integral, repeated commutators create
no new denominator. If the Roy connection has filtration degree at most
zero, every term stays in the same shift-correct window. If it has positive
degree `c`, the exact replacement is a halo of width `hc`; retaining
`L=O_p(T)` then requires `hc=O(T)`. The example
`x^2 d/dx`, for which `delta^a(x)=a!x^(a+1)`, proves that this halo condition
cannot be omitted.

If the connection matrices have norm polynomial in `T+h`, (3.3) becomes

```text
log ||J_h(H_T)||=O_p(T+h log(T+h+2)).                 (4.6)
```

For the current Roy connection its additive filtration degree is at most
zero. Therefore `L=O_p(A)` even when the jet cutoff grows independently;
the extra Hasse cost is archimedean and remains below the Roy exponent.

## 5. Evaluation and constant label

Choose the standard-monomial section with `i(1)=1`. Normal-form division
then has `pi(1)=1`, so `P_T` fixes the labelled constant. For every
evaluation augmentation `epsilon` factoring through the relation quotient,

```text
epsilon P_T=epsilon,     epsilon d=0.                 (5.1)
```

For a non-tangent Roy connection, the valid jet augmentation is

```text
epsilon_h=epsilon composed with pr_0.                 (5.2)
```

The row `r=0` of `J_h(d)` is `d`, so (5.2) annihilates the prolonged
differential. The off-diagonal blocks of `J_h(P_T)` retain the conormal
return instead of falsely treating the quotient as connection-stable. A
full componentwise jet evaluation requires a separately emitted conormal
target.

## 6. Homological perturbation: valid route and exact boundary

If one instead writes the full differential as `d=d_0+eta`, with `eta`
strictly lowering a finite filtration, the basic perturbation sum

```text
h=h_0 sum_(n>=0)(-eta h_0)^n                         (6.1)
```

is finite and proves existence. Formal nilpotence alone does not prove the
linear denominator bound. If an application of `h_0` at level `s` can cost
`D^s`, a length-`T` alternating path can cost

```text
D^(T+(T-1)+...+1)=D^(T(T+1)/2).                      (6.2)
```

This is realized by the filtered operator model
`h_0(e_s)=D^(-s)f_s`, `eta(f_s)=e_(s-1)`. Thus a naive Neumann-series ledger
can be quadratic even though the perturbation lowers filtration.

The minimal extra hypothesis for using (6.1) with `L=O(T)` is **path
summability**: the total negative `D`-valuation along every alternating
local rewrite/perturbation path is at most `cT+c'`. A single combined
well-founded potential, decreased by every local rewrite and perturbation
edge with bounded edge valuation, is a sufficient certificate. For pure
BIR--Hasse prolongation this extra hypothesis is unnecessary: applying the
connection-Hasse functor directly to (3.2) avoids the Neumann series.

## 7. Precise remaining boundary

The following relation-factor statement is now proved from the advertised
input:

```text
fixed S-localized monic t-saturated Rees/Schreyer package
 + shift-correct cumulative windows
 + filtration-nonincreasing integral Roy connection
 => controlled Hasse contraction with L=O_p(A).       (7.1)
```

Still not supplied by (7.1):

```text
literal identification with the complete four-face production bulk;
primitive integral descent at primes dividing D;
the same-object BIR-7 snake map to Z/a_N Z;
the FFR adjacency and T2 metric diagrams.
```

Accordingly, arbitrary fixed-prime controlled-contraction existence over
the fixed localization is closed; arbitrary fixed-prime integral BIR and
Gate G are not.

## 8. Low-memory checker

Run

```text
python computations/t4_bir_hasse_contraction_existence.py
```

For the localized monic relation `(2X-t)`, its degree-`T` normal-form
contraction has the sharp clearing exponent `2^T`. The checker uses
noncommuting integral connection matrices and verifies (4.5) for
`1<=T<=8`, through jet order five. It confirms that the same `2^T`, not
`2^(T(h+1))`, clears every prolonged identity and reports
`BIR_HASSE_CONTRACTION_EXISTENCE=PASS`.
