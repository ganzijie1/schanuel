# Actual Roy exterior-profile selection and Farkas audit

Date: 2026-11-28

## 0. Verdict

This note asks whether one can modify the Waldschmidt--Roy selection so that
the **selected** polynomial

```text
P_N(Z,W)=sum_j p_j(Z)W^j,       f_N(z)=P_N(z,e^z),
n=2r=N^(rho+o(1))
```

retains the current height, disk smallness, exact origin order and finite
`A_fin`, while its Hankel--Wronskian has

```text
M_ext(P_N,n)=o(nU),             U=N^(u+o(1)).       (0.1)
```

There is a uniform no-go for every modification based only on a predeclared
linear coefficient profile: sparse `W` support, nonuniform `deg p_j`, blocks,
random support, and a change to any Roy-admissible five-tuple all fail the
same three-line Farkas certificate.

Let the free rank of the profile be

```text
L_N=sum_(j active)(deg p_j+1)=N^(ell+o(1)).          (0.2)
```

The Waldschmidt convex-body selection with height `exp(N)` and smallness
`exp(-N^u)` requires

```text
ell>2u-1.                                            (0.3)
```

Even the least expensive generic exterior profile on an `L_N`-dimensional
derivation-invariant family has order at least

```text
n(L_N-n)+1=N^(ell+rho+o(1)).                         (0.4)
```

Thus a profile-uniform proof of (0.1) would require `ell<u`.  Roy
admissibility gives `u>s_0>1`.  But

```text
ell>2u-1>u.                                          (0.5)
```

The contradiction does not depend on the active numerical tuple.  In
Farkas form, add

```text
ell-2u+1>0,       u-ell>0,       u-1>0;             (0.6)
```

the left side and right side both sum to zero, so the three strict
inequalities are infeasible.

The result is deliberately scoped.  It does **not** prove that the actual
Roy point cannot lie on an exceptional nonlinear cancellation locus where
many exterior modes vanish.  The present selection theorem neither selects
such a locus nor proves that it meets the Roy body.  A precise new theorem
which would suffice is stated in Section 7.

```text
SPARSE/DEGREE-PROFILE UNIFORM SELECTION:             NO-GO
ALL ROY-ADMISSIBLE FIVE-TUPLES:                     NO-GO
NONUNIFORM DEGREES:                                 NO IMPROVEMENT
CONSECUTIVE BLOCKS:                                 ADDITIVE-OPTIMAL, STILL NO-GO
RANDOM OR SIDON SUPPORT:                            WORSE
MANY BLOCKS WITH ONE ACTUAL P_N/A_fin:              NO IMPROVEMENT
ACCIDENTAL EXTERIOR CANCELLATION FOR ACTUAL P_N:    NOT EXCLUDED
EXCEPTIONAL-LOCUS ROY SELECTOR:                     NEW THEOREM REQUIRED
SCHANUEL PROVED:                                    FALSE
```

## 1. Constraints that must be retained

For a general Roy five-tuple `(t_0,t_1,s_0,s_1,u)`, the strict conditions
used by the current proof are

```text
max(1,t_0,2t_1)<min(s_0,2s_1),
max(s_0,s_1+t_1)<u<(1+t_0+t_1)/2.                   (1.1)
```

In particular

```text
u>1,       u>t_0,       t_1<u/2.                    (1.2)
```

The finite endpoint uses `n=2r`, with `rho<=t_1` in the synchronized
construction.  Hence `rho<u/2`, and the Cauchy-integrality order

```text
nu=Theta(U/log N)=N^(u-o(1))                         (1.3)
```

satisfies `n<=nu+1`.  Therefore changing the coordinate profile would not
by itself destroy the exact-order derivative orbit or the formula for
`A_fin`.  The obstruction below occurs earlier: no current selector can
simultaneously supply enough variables and a uniformly subcritical exterior
profile.  Requiring the prescribed nonzero `A_fin` Pluecker coordinate can
only shrink the candidate set.

When the theta endpoint rank is also retained, one needs

```text
t_0+rho>2u-1,       0<rho<=t_1.                     (1.4)
```

Nothing below relaxes (1.4).  The no-go already follows without using it.

## 2. Universal best-case exterior-profile floor

Put

```text
V=direct_sum_j e^(jz) C[z]_(<m_j),       L=sum_j m_j.
```

On the occupation profile `c=(c_j)`, `sum c_j=n`, the induced exterior
operator has semisimple weight and nilpotent length

```text
wt(c)=sum_j j c_j,
delta(c)+1=1+sum_j c_j(m_j-c_j).                     (2.1)
```

The generic exterior cyclic order is

```text
M_profile=sum_s(1+max_(wt(c)=s) delta(c)).           (2.2)
```

For every degree profile and `1<=n<L`,

```text
M_profile>=n(L-n)+1.                                 (2.3)
```

Here is a direct proof.  Concatenate the Jordan-chain bases into an ordered
list of `L` states.  The poset of `n`-subsets has a saturated chain of
length `n(L-n)+1`, from the first `n` states to the last `n` states, moving
one selected state one step right at a time.  Record for each member of the
chain the pair

```text
(spectral weight, internal rank above the minimum for its occupation).
```

An internal move strictly raises the second coordinate.  Crossing a block
boundary strictly raises the first.  Thus all recorded pairs are distinct.
For weight `s`, the second coordinate lies between `0` and `Delta_s`, so
all pairs are counted by (2.2).  This proves (2.3).

Equality is attained by one Jordan chain.  Consequently (2.3) is already
the **best possible** generic complexity among all nonuniform degree
profiles.  Broad `W` profiles are worse.  For example, if `S=N^b` modes
of common length `N^a` form an arithmetic progression and `L=N^(a+b)`,
then the exact profile formula normally has power

```text
a+b+2rho=ell+2rho,                                   (2.4)
```

rather than the best-case `ell+rho` in (2.3).

The word generic is essential: special coefficient equations may cancel
some weight components.  The sharpness theorem in
`T4-HANKEL-WRONSKIAN-EXTERIOR-SPECTRUM-NORMING-AUDIT.md` shows that a
predeclared profile alone cannot guarantee those cancellations.

For the actual returned `P_N`, the condition is finite and computable.  The
profile envelope is obtained from the dynamic program

```text
F(j,k,s)=max_(0<=c<=min(m_j,k))
          [F(j-1,k-c,s-jc)+c(m_j-c)],               (2.5)
F(-1,0,0)=0,
M_profile=sum_s(F(B,n,s)+1).
```

To exploit exceptional cancellation, form the exact determinant
`det(f^(a+b))_(a,b<n)`, collect its coefficients as
`sum_s h_s(z)e^(sz)`, delete the zero `h_s`, and compute

```text
M_ext(P_N,n)=sum_(h_s!=0)(deg h_s+1).                (2.6)
```

The actual-profile gate is exactly

```text
M_ext(P_N,n)/(nU) -> 0,                              (2.7)
```

together with a nonzero coefficient in the labelled `A_fin` Pluecker line
whose inverse-norming and transition cost is `o(nU)`.  Formula (2.5) is a
cheap rejection test; (2.6) is the decisive test.  Neither test is currently
controlled by the Roy selector, but both are algorithmic for every returned
polynomial.

## 3. The Farkas no-go

The Waldschmidt body has coefficient height exponent one.  Restricting it
to any fixed linear coefficient family of rank `N^ell` leaves the standard
volume condition

```text
N * N^ell >> U^2,
1+ell>2u.                                            (3.1)
```

This is exactly (0.3).  On the other hand, (2.3) and `rho<ell` give the
generic profile power `ell+rho`.  Since `nU` has power `u+rho`, a uniform
profile theorem proving (0.1) needs

```text
ell<u.                                               (3.2)
```

But (1.2) and (3.1) imply

```text
ell>2u-1=u+(u-1)>u.                                  (3.3)
```

This is not a defect of the active choice
`(6/5,3/5,32/25,33/50,27/20)`.  It holds throughout the open Roy chamber.
The reoptimized tuple

```text
(6/5,2/3,41/30,41/60,11/8)
```

passes all Roy inequalities, but still has `2u-1=7/4>u=11/8`; changing
the five-tuple cannot reverse (3.3).

## 4. Sparse and nonuniform variants

### 4.1 Fixed or boundedly many modes

One mode gives the optimal order `n(L-n)+1`, but its free-rank exponent is
at most `t_0`.  From (1.2),

```text
2u-1-t_0=(u-1)+(u-t_0)>0,                            (4.1)
```

so it cannot meet (3.1).  The same holds for any bounded number of modes.

### 4.2 Growing consecutive support

Let a block contain `S=N^b` modes and have total free rank `N^ell`.
The capacity condition remains `ell>2u-1`.  Consecutive modes minimize
additive growth: for a set `K` of `S` integer frequencies,

```text
|K+...+K| >= n(S-1)+1.                               (4.2)
```

Restricted sums obey the analogous
`|n wedge K|>=n(S-n)+1` when `S>=n`.  Arithmetic progressions attain these
bounds.  Random, separated or Sidon-like supports only create more exterior
frequencies, so they cannot beat (2.3).

### 4.3 Nonuniform `deg p_j`

Dyadically group the nonzero chain lengths `m_j`.  One group carries a
`1/O(log N)` fraction of `L`, which does not alter its exponent.  Applying
(2.3) to the complete profile, or the additive bound to this nearly uniform
group, recovers the same best-case power `ell+rho`.  Moving variables from
many short chains to one long chain approaches equality in (2.3), but then
returns to the one-mode capacity failure (4.1).

### 4.4 Choosing the support after seeing the body

There are only polynomially many ambient monomials.  The logarithm of the
number of supports of size `D=N^ell` is `N^(ell+o(1))`.  The coefficient
box contributes entropy `N^(1+ell+o(1))`, while the small-value load is
`N^(2u+o(1))`.  Support choice therefore does not change (3.1): its
combinatorial entropy is one full power of `N` smaller than coefficient
height entropy.  This also rules out a random-support improvement at the
exponent level.

## 5. Blocks and many auxiliary polynomials

Splitting the coefficient family into blocks does not produce one selected
`P_N` with a smaller Hankel exterior.  If every block must be small on the
complete Roy disk, the volume loss is paid in every block.  If it is paid
only after summing the blocks, the returned vector mixes the blocks and is
the original wide-spectrum selection.

Selecting separate polynomials and wedging their values changes the source
object.  It is no longer the derivative orbit

```text
P_N,DP_N,...,D^(n-1)P_N
```

whose origin coefficients define the current `A_fin`.  Moreover determinant
norms, coefficient heights, denominators and finite indices all multiply,
so their logarithms add along with the smallness gains.  Randomizing blocks
does not create a `gain=sum, cost=max` determinant norm.

One may lower the requested gain per block, but then their sum is not a
single function bounded by `exp(-U)` on the Roy disk.  This weakens the
input to the exact-order and finite-owner construction and is not an
admissible replacement for the current final target.

## 6. What the no-go does not prove

For a fixed profile, the coefficients of the exterior weight components are
polynomials in the coefficients of `P`.  They can vanish on a proper
nonlinear locus.  A small example already cancels one Hankel weight, so
`M_ext(P,n)` need not equal the generic value (2.2).

To beat (3.3), however, the actual selected point must exhibit a power-size
compression.  If its effective ODE order is at least the selector capacity
`N^(2u-1+o(1))`, then relative to the best generic order `nL` it needs

```text
M_ext(P_N,n)/(nL)
 <= N^(1-u+o(1)),                                    (6.1)
```

before asking for a strict little-oh margin.  Since `u>1`, this is a genuine
power saving, not a logarithmic refinement.  Exact contact supplies only

```text
M_ext(P_N,n)>=n(nu-n+1)=N^(u+rho-o(1))/log N,        (6.2)
```

which shows that the desired exceptional order is possible in scale but
does not select it.

## 7. Exact new theorem required

The profile route can be replaced only by a selector which sees the
nonlinear exterior equations.  A sufficient statement is:

```text
ExceptionalExteriorRoySelector:
  for some Roy-admissible tuple and some rho satisfying
       2u-1-t_0<rho<=t_1,
  for all large N there is an integral P_N such that

  (i)   deg_Z P_N<=N^(t_0+o(1)), deg_W P_N<=N^(t_1+o(1)),
        H(P_N)<=exp(N^(1+o(1)));
  (ii)  sup_(|z|<=N^(s_1+o(1))) |P_N(z,e^z)|
        <=exp(-N^(u+o(1)));
  (iii) nu=ord_0 P_N(z,e^z)>=N^(u-o(1))/log N and n=2N^rho<=nu+1;
  (iv)  M_ext(P_N,n)<=nU/omega(N), where omega(N)->infinity
        (the contact-compatible model scale is O(nU/log N));
  (v)   the nonzero exterior coefficient used in the inverse inequality
        is the same labelled rational line as det A_fin, with total
        inverse-norming, denominator and metric transition cost
        o(nU), without an extra factor log N multiplying M_ext;
  (vi)  the prescribed selected-prime A_fin Pluecker coordinate is nonzero
        (and a unit after the declared normalization).
```

Clauses (iv)--(vi), not another choice of five exponents, are the new
content.  Current Waldschmidt/Roy convex-body selection proves (i)--(iii)
but is blind to the nonlinear cancellation and labelled-Pluecker clauses.
The fixed power condition `M_ext<=N^(u+rho-epsilon)` would be impossible,
because (6.2) is larger than it for every fixed `epsilon>0`.  Thus the
available window is necessarily logarithmic (or another little-oh factor),
and clause (v) must prevent the inverse estimate from spending that saving.
If the stated theorem were proved, the exterior-spectrum inverse step would
have a strict asymptotic margin while retaining the existing exact-order and
finite owner.  It is not presently available.

## 8. Reproduction

Run

```powershell
python computations/check_t4_actual_roy_exterior_profile_selection_farkas.py
```

The checker verifies both Roy tuples, the exact Farkas identities, the
profile lower bound for every degree partition through a finite exhaustive
range, the saturated-chain certificate, additive sumset minimality, and the
active/reoptimized exponent ledgers.
