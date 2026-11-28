# MBIST marked higher-Fitting / Smith specialization theorem

## 0. Status and intended use

This note proves a finite-level commutative-algebra theorem that can be used
as the Smith-control component of MBIST.  It does **not** prove the missing
MBIST estimates: those estimates must verify the hypotheses below at every
required specialization.

The result keeps three objects separate:

1. the specialized module `N=M tensor_Lambda S`;
2. the specialized marked cyclic module `L tensor_Lambda S`, where
   `L=Lambda m subset M`;
3. its actual image `S x subset N`, where `x=1 tensor m`.

The difference between (2) and (3) is exactly a Tor/control error.  Suppressing
it gives a false theorem (Section 6.2).

Throughout, `S=Lambda/I` is a PID, or is a semilocal ring whose localizations
at the relevant height-one primes are DVRs.  The global PID statement is
given first; the DVR-local version is what MBIST normally needs prime by
prime.

## 1. Fitting and marked determinantal data

Let

```
Lambda^a --A--> Lambda^b --> M --> 0
```

be a finite presentation, and let `v in Lambda^b` lift the marked class
`m in M`.  Put

```
S = Lambda/I,
N = M tensor_Lambda S = coker(A_bar),
x = class(v_bar) in N,
Q = N/Sx = coker([A_bar | v_bar]).
```

Thus all the higher determinantal data required below are computable:

```
D_k = Fitt_k^S(N) = I_(b-k)(A_bar),
G_k = Fitt_k^S(Q) = I_(b-k)([A_bar | v_bar]).              (1.1)
```

We use `I_r=0` above the matrix rank and `I_r=S` for `r<=0`.  The actual
marked annihilator is the scalar colon ideal

```
H = Ann_S(x) = {s in S : s v_bar belongs to im(A_bar)}.    (1.2)
```

It is important that `H` is computed after specialization.  It is generally
larger than the specialization of `Ann_Lambda(m)`.

## 2. Exact Tor/control error

Set `L=Lambda m` and `C=M/L`.  The sequence

```
0 --> L --> M --> C --> 0
```

gives the exact base-change segment

```
Tor_1^Lambda(M,S) --> Tor_1^Lambda(C,S) --partial-->
L tensor S --> M tensor S --> C tensor S --> 0.            (2.1)
```

Define the control error

```
E_I(m) = ker(L tensor S --> N)
       = im(partial)
       = coker(Tor_1(M,S) --> Tor_1(C,S)).                  (2.2)
```

If `J=Ann_Lambda(m)`, then `L tensor S = S/J_S`, where
`J_S=(J+I)/I`, and

```
0 --> E_I(m) --> S/J_S --> S/H --> 0.                      (2.3)
```

Consequently

```
E_I(m) = H/J_S                                             (2.4)
```

as subquotients of `S`.  Formula (2.4), not naive substitution in `J`, is the
marked control formula.  In particular, Tor-independence is the checkable
condition `E_I(m)=0`, equivalently `H=J_S`.  The theorem below also allows a
nonzero error, provided the corrected ideal `H` is used.

## 3. The marked maximum-Smith theorem

### Theorem 3.1 (PID form)

Let `S` be a PID and let `N` be a finite torsion `S`-module with exactly `t`
nonunit Smith factors

```
d_1 | d_2 | ... | d_t,
N isomorphic to direct_sum_(i=1)^t S/(d_i).                (3.1)
```

Let `x in N`, `Q=N/Sx`, `D_k=Fitt_k(N)`, `G_k=Fitt_k(Q)`, and
`H=Ann_S(x)`.  The following are equivalent.

**(A) Marked maximum Smith line.**

```
N = Sx direct_sum Q,       Sx isomorphic to S/(d_t).       (3.2)
```

**(B) Corrected marked order.**

```
H = (d_t) = D_0 : D_1.                                    (3.3)
```

Here the colon is an ideal quotient and `D_1=S` when `t=1`.

**(C) Full marked higher-Fitting certificate.**

```
H = D_0 : D_1,
D_0 = H G_0,
G_k = D_(k+1)                 for every 0 <= k < t,
G_k = S = D_(k+1)             for k >= t.                 (3.4)
```

Equivalently, without cancelling ideals, the direct-sum convolution holds:

```
D_k = G_(k-1) + H G_k,       G_(-1)=0, for every k>=0.     (3.5)
```

Thus the marked quotient deletes the **largest**, rather than an unspecified,
Smith factor exactly when its whole Fitting staircase shifts one step.

### Proof

The Smith decomposition gives

```
D_k = (d_1 ... d_(t-k))       (0 <= k < t),               (3.6)
D_k = S                       (k >= t).
```

Hence `D_0:D_1=(d_t)`.

If (A) holds, `Q` has Smith factors `d_1,...,d_(t-1)`, so (3.4) follows
immediately from (3.6); the general direct-sum formula for Fitting ideals
gives (3.5).

Assume (B).  Localize at a prime `pi`.  Write

```
N_(pi) = direct_sum_i S_(pi)/(pi^(a_i)),  a_1<=...<=a_t.
```

The equality `Ann(x)_(pi)=(pi^(a_t))` says that some coordinate of `x` in a
summand with exponent `a_t` is a unit modulo `pi`.  Elementary automorphisms
among the summands first make that coordinate the standard generator and
then clear every other coordinate.  Therefore

```
N_(pi) = S_(pi)x direct_sum Q_(pi).
```

This holds at every prime dividing `d_t`; away from `d_t` all modules vanish.
The local splittings imply the global finite torsion splitting over the PID.
Thus (B) implies (A).  Finally (C) contains (B), while (A) implies (C), proving
the equivalence.  QED.

### Corollary 3.2 (DVR valuation form)

Over a DVR with uniformizer `pi`, put

```
delta_k(N)=v_pi(Fitt_k(N)),  delta_k(Q)=v_pi(Fitt_k(Q)).
```

Then `x` generates a maximum Smith line if and only if

```
length(Sx)=delta_0(N)-delta_1(N),                           (3.7)
delta_k(Q)=delta_(k+1)(N) for all k>=0.                    (3.8)
```

The second line is redundant after (3.7) in an exact PID/DVR computation,
but is the useful independent certificate in MBIST: it detects a wrong
marked lift, a lost rank, or a hidden specialization relation.

## 4. Specialization theorem with control error

### Theorem 4.1 (marked specialization)

Use the finite presentation and marked lift in Section 1.  Suppose:

1. `S=Lambda/I` is a PID (or work primewise over its DVR localizations);
2. `N=coker(A_bar)` is finite torsion with `t` nonunit Smith factors;
3. the corrected annihilator `H` is computed by the syzygy/colon condition
   (1.2), equivalently from the Tor correction (2.3);
4. the determinantal ideals of `A_bar` and `[A_bar|v_bar]` satisfy (3.4).

Then the specialized marked class generates the largest Smith factor as a
direct summand:

```
N = Sx direct_sum Q,    Sx isomorphic to S/(D_0:D_1).      (4.1)
```

If one wants the **generic marked line itself** to specialize faithfully, add
the control hypothesis

```
E_I(m)=0, equivalently Tor_1(M,S) --> Tor_1(C,S)
is surjective, equivalently partial=0, equivalently H=J_S. (4.2)
```

Without (4.2), conclusion (4.1) remains valid with the actual image `Sx`, but
one may not identify it with `L tensor S`.

### Finite check list for MBIST

At every `I_n` and every relevant prime, it is enough to certify:

```
MBIST-M1  rank(A_bar) and the number t of nonunit Smith factors;
MBIST-M2  all determinantal valuations delta_k(N), not only delta_0;
MBIST-M3  the scalar colon H=(im A_bar : v_bar);
MBIST-M4  delta_k(Q)=delta_(k+1)(N) for 0<=k<t;
MBIST-M5  E_(I_n)(m)=H/J_S, and E=0 if generic-line fidelity is required.
```

These are finite matrix/syzygy computations.  `MBIST-M2` and `MBIST-M4` can
be obtained by Smith form, determinantal ideals, or a certified sequence of
fraction-free pivots.  `MBIST-M3` is a single augmented linear-system/colon
calculation.  A Rees construction is optional: the homogenized presentation
`[A_bar | z v_bar]` records the same marked determinantal filtration, but it
does not remove the need for (2.1).

## 5. Derived and adjugate interpretations

The two-term perfect complex

```
P = [S^a --A_bar--> S^b]
```

and its marked cone obtained by adjoining `v_bar` have `H_0(P)=N` and marked
quotient `Q`.  Their determinantal/Fitting ideals are exactly `D_k` and
`G_k`.  Before base change, the derived tensor

```
[Lambda^a --A--> Lambda^b] tensor^L_Lambda S              (5.1)
```

retains the `Tor_1` homology that ordinary cokernel notation hides.  Thus a
"derived Fitting" formulation is sound only if both homological degrees are
kept; replacing (5.1) by `coker(A_bar)` alone cannot establish marked-line
fidelity.

For a square full-rank presentation, the colon test can also be checked by
the adjugate:

```
s v_bar in im(A_bar)
iff adj(A_bar) s v_bar is divisible by det(A_bar),          (5.2)
```

prime by prime.  This is a computational shortcut, not a substitute for the
higher minors: `det(A_bar)` gives only `Fitt_0`.

## 6. Sharp counterexamples

### 6.1 `Fitt_0` alone does not identify the maximum factor

Over `Z`,

```
N_1 = Z/2 direct_sum Z/8,     Smith=(2,8),
N_2 = Z/4 direct_sum Z/4,     Smith=(4,4).
```

Both have `Fitt_0=(16)`, but only `N_1` has an element of order `8`.
Their higher ideals separate them:

```
Fitt_1(N_1)=(2),              Fitt_1(N_2)=(4).
```

Consequently `Fitt_0` or a determinant cannot certify a largest Smith line.

### 6.2 Ignoring Tor creates a nonexistent marked line

Let `Lambda=Z[t]`, `I=(t)`, and

```
M=Lambda/(2,t^2),             m=t mod (2,t^2).
```

Then `L=Lambda m` is isomorphic to `Lambda/(2,t)`, hence
`L tensor_Lambda Z = Z/2`.  But

```
N=M tensor_Lambda Z=Z/2,      x=1 tensor m=0.
```

The entire apparent line is killed by the connecting morphism:

```
E_I(m)=Z/2.
```

Thus specializing the generic annihilator predicts a nonzero line while the
actual specialized marked class is zero.

### 6.3 A nonmaximal marked factor fails the shifted staircase

Take `N=Z/2 direct_sum Z/8` and mark the generator of `Z/2`.  Then

```
H=(2),                         D_0:D_1=(8),
Q=Z/8,                         Fitt_0(Q)=(8) != Fitt_1(N)=(2).
```

The class is a direct summand, but not the maximum Smith line.  The marked
higher-Fitting test distinguishes these two requirements.

## 7. Exact boundary

The theorem proves the algebraic implication

```
verified MBIST-M1--M5  ==>  marked maximum Smith direct summand.
```

It does not prove uniform bounds on the ideals, stability in `n`, or the
required MBIST asymptotic exponent.  Those remain application-specific.

```
MARKED_HIGHER_FITTING_SMITH_THEOREM       PROVED
TOR_CONTROL_FORMULA                       PROVED
FITT0_ONLY_CRITERION                      FALSE
UNIFORM_MBIST_M1_TO_M5                    OPEN
SCHANUEL_PROVED                           FALSE
```
