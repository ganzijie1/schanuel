# T4 monic moving Roy--Hasse flag and same-object return audit

Date: 2026-11-27

## 1. Verdict

The RH theta-prefix pattern has an exact algebraic realization on the
principal thickened Roy image which is stronger than the previously recorded
rational-rank statement.  Let

```text
R=Z[1/c,V],       S=R[U],
f=U^d+a_(d-1)(V)U^(d-1)+...+a_0(V) in S                 (1.1)
```

be monic after one fixed localization, and fix a maximum thickening order
`H`.  In the single endpoint `S/(f^H)`, put

```text
W_a=direct_sum_(0<=h<a) f^h R,          0<=a<=H.       (1.2)
```

Then every `W_a` is a primitive based direct summand of `S/(f^H)` as an
`R`-module.  The coefficient readout

```text
sum_(h<a) f^h q_h(V) |-> (q_0,...,q_(a-1))             (1.3)
```

is integral over `R`, prefix compatible, and has Smith content one.  This is
not a splitting asserted on the whole thickened quotient: it is an exact
splitting on the displayed restricted Roy flag.

For the moving relation `f_t=f(U+t,V)`, translation gives based integral
isomorphisms

```text
tau_m: (S/(f^H)) tensor R[t]/(t^(m+1))
       -> R[U,t]/(t^(m+1),f_t^H),                       (1.4)
```

compatible with every `t`-prefix and carrying `W_a` onto
`W_a(t)=direct_sum_(h<a) f_t^h R`.  Its inverse is `U |-> U-t` with `t`
fixed (equivalently, the inverse family uses parameter `-t`).  Therefore all restricted conormal layers return without a
Vandermonde inversion, factorial division, or new Smith factor.

Combining this flag with the actual invariant Roy jets gives

```text
Theta_a(P)=sum_(h=0)^(a-1) f^h (D^h P)(V,3) mod f^H.   (1.5)
```

For `a<=B+1`, its rank is exactly `a(A+1)`.  The inverse cost belongs only to
the already isolated operator--Vandermonde block; the embedding (1.2) adds
no integral-content loss.  At `a=B+1` the full coefficient rank
`(A+1)(B+1)` is reached.

This closes a genuine same-endpoint, prefix-compatible moving return on the
restricted principal symbol.  It does not close the map from that symbol to
the literal relation/four-face endpoint, nor the T2 weighted exterior
consumer.

```text
MONIC_RESTRICTED_REES_FLAG_PRIMITIVE: PROVED
RESTRICTED_CONORMAL_READOUT_CONTENT: 1
MOVING_FLAG_TRANSLATION_ISOMORPHISM: PROVED
ALL_T_PREFIXES_COMPATIBLE: PROVED
RESTRICTED_THETA_RANK: a(A+1)
NEW_FLAG_SMITH_HEIGHT: 0
ACTUAL_Q_T4_FLAG_PRESERVATION: OPEN
ACTUAL_RETURNED_FACE_HOMOLOGY_PROJECTION: OPEN
T2_WEIGHTED_EXTERIOR_IDENTIFICATION: OPEN
TOTALIZED_MONIC_MOVING_ROY_FLAG: CANDIDATE_THEOREM
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Primitive flag theorem

Polynomial division by the monic `f^H` gives a based `R`-module
identification

```text
S/(f^H)=R<1,U,...,U^(dH-1)>.                           (2.1)
```

For `0<=h<H`, the leading `U`-term of `f^h` is `U^(dh)`.  In the rows
`1,U^d,...,U^(d(H-1))`, the coordinate matrix of
`1,f,...,f^(H-1)` is triangular with diagonal one.  It extends to an
invertible triangular change of the basis (2.1).  Hence every leading subset
in (1.2) is primitive and split.  In particular, no determinant, gcd, or
saturation factor is hidden in (1.3).

The point of fixing the maximum `H` is essential.  The quotients
`S/(f^a)` do not form a direct system under the naive identity map.  The
prefixes in (1.2) instead live in one literal endpoint `S/(f^H)`, exactly as
the RH prefix argument requires one composite object rather than unrelated
objects at successive levels.

If the leading coefficient of the original relation is `c` rather than one,
the theorem is applied over `Z[1/c]`.  Descent to the original lattice owns
one fixed-relation localization factor.  The statement does not declare that
factor free or repeat it at every Hasse level.

## 3. Moving Hasse return

Translation is the algebra homomorphism

```text
tau_t: U |-> U+t,       V |-> V,       f |-> f_t.      (3.1)
```

It has inverse `U |-> U-t`.  It consequently maps `(f^H)` onto `(f_t^H)`
and proves (1.4).  Reduction modulo `t^(b+1)` commutes with both maps, so
orders `b=0,...,m` are literal leading prefixes of one map.  On the
restricted flag,

```text
tau_t(sum_h f^h q_h(V))=sum_h f_t^h q_h(V).            (3.2)
```

Thus the coefficient tuple in (1.3) is unchanged.  The moving return keeps
the entire nilpotent information; specialization `t=0` or projection to
`S/(f)` would kill the positive layers and is not used as the return map.

For the parabola `f=U^2-V`, (3.1) gives

```text
f_t=f+2Ut+t^2.                                         (3.3)
```

Changing the sign convention for `f` gives the previously audited velocity
`-2U`.  This sign has no effect on primitivity or the inverse translation.

## 4. Attachment to the actual Roy symbol

For

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,
D=partial_Z+W partial_W,
Y_h(P)=(D^hP)(V,3),                                    (4.1)
```

the first `a` jet rows on the columns `j=0,...,a-1` form the square
operator--Vandermonde block

```text
det J_a=
 [3^(a(a-1)/2) product_(j=1)^(a-1) j!]^(A+1).         (4.2)
```

The flag readout (1.3) turns (1.5) back into exactly these rows.  Therefore
the primitive embedding theorem and (4.2) give

```text
rank Theta_a=a(A+1),       a<=B+1.                     (4.3)
```

The denominator of the operator inverse divides
`3^(a-1)(a-1)!`, and its logarithmic norm is
`O(a log(A+a+2))`.  This is the same owner already present in the restricted
multi-auxiliary audit.  The monic Rees flag contributes content one and must
not be charged a second time.

With the current parameters

```text
rho=33/50,       t1=3/5,       u=27/20,                (4.4)
```

both possible repeated losses remain subcritical:

```text
rho+t1=63/50<u,       2rho=33/25<u.                    (4.5)
```

Translation coefficients have logarithmic column height
`O(H log(H+m+2))`; this has power `rho`, not `2rho`, when the map is applied
once to the whole flag.  Iterating independently cleared changes of basis at
every prefix would create an artificial quadratic charge and is forbidden.

## 5. RH methodology transferred, and its boundary

The useful RH pattern is not the name "theta".  It is the following typed
chain:

```text
one composite endpoint
 -> literal primitive prefix flag
 -> integral output correspondence
 -> exact prefix return with an owned price
 -> high-rank consumer before scalar contraction.      (5.1)
```

Equations (1.2)--(3.2) supply the first four fields on the restricted monic
principal symbol.  Their exchange price is one after the fixed localization.
The RH automorphic Hecke/Rallis/seesaw suppliers do not transfer: no accepted
RH theorem is used as a theorem about exponential relations, and the local
workspace RH/Lean corpus is used only as methodology to be independently
reproved on T4.

The Hasse--Schmidt interpretation of an algebra map into truncated polynomial
rings is standard; Vojta's jet formalism and Narvaez--Macarro's divided-power
formalism support that object type.  They do not imply (4.3), preserve the
literal four-face endpoint, or provide a Schanuel product formula.  The
specific flag theorem above is proved directly by monic triangularity.

Primary references:

- Paul Vojta, *Jets via Hasse--Schmidt Derivations*,
  https://math.berkeley.edu/~vojta/jets.pdf.
- Luis Narvaez--Macarro, *Hasse--Schmidt derivations, divided powers and
  differential smoothness*, Ann. Inst. Fourier 59 (2009),
  https://www.numdam.org/articles/10.5802/aif.2513/.

## 6. Exact candidate theorem for Gate I

The next statement is now narrower than a generic moving-thickening return.

> **TotalizedMonicMovingRoyFlag.**  For the fixed contrary relation prime,
> after its one allowed monic localization, the literal map `q_T4` from the
> raw coefficient/jet object to the signed relation/conormal/four-face
> totalization satisfies all of the following on the flag (1.2):
>
> 1. it sends the same vectors `Theta_H(P_i)` into one saturated based
>    endpoint and is injective on the selected short span;
> 2. the induced Smith content of every leading flag is bounded by the fixed
>    localization owner times `exp(o(r N^u))`;
> 3. its returned-face block has zero projection on the surviving evaluated
>    Hasse homology, so the required augmented null-homotopy exists;
> 4. translation (3.1), its inverse, the primitive constant and the Roy
>    evaluation augmentation form one commuting based diagram;
> 5. the transported exterior form is the actual rank-`r` T2 weighted form
>    (with a proved transverse complement), with restricted inverse angle
>    `exp(o(r N^u))`;
> 6. the same `r` Roy-small rows give a nonzero arithmetic determinant whose
>    conjugates and denominators are charged once.

Clauses 1--2 are now free of an intrinsic principal-symbol Smith obstruction:
the input flag has content one.  Clause 3 is necessary because evaluated
Hasse homology survives in positive degree; formal totalization alone cannot
imply it.  Clauses 4--6 are precisely the same-object T4-to-T2 and arithmetic
return not supplied by the present corpus.

This candidate is finitely testable as soon as the missing literal `q_T4`
blocks are emitted: restrict their matrices to the columns (1.5), test
primitive rank and Smith content, compute the ker-to-coker homology
projection, and compare the pulled-back weighted Gram.  No generic-position
argument is needed.

## 7. Consequence

The moving infinitesimal route is not blocked by principal thickening,
prefix compatibility, or integral conormal readout.  Those three issues are
closed on the actual restricted Roy symbol.  It cannot yet be promoted to a
Schanuel proof because the literal production/four-face quotient may kill or
distort this primitive flag, and because no same-object T2 weighted
determinant return has been constructed.

The first missing object is therefore the matrix of `q_T4` on (1.5), not
another abstract Hasse layer and not another collection of cross-cutoff T2
Pluecker lines.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_monic_moving_roy_hasse_flag.py
```

The checker verifies monic triangular primitivity, all leading flag minors,
moving translation and inverse prefixes, the operator--Vandermonde rank and
determinant, and the exact exponent inequalities.
