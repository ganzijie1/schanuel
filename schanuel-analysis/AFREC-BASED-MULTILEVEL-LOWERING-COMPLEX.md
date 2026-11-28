# AFREC based multilevel lowering complex

Date: 2026-11-26

## 1. Verdict

There is a deterministic finite **algorithmic** replacement for the false
claim that hidden lowering vanishes, once the bases, orders, and pivot rule
are declared.  Fraction-free leading-term elimination emits
a based filtered presentation over one explicit localization.  It always
terminates because every nonpivot remainder has strictly smaller filtration
weight.  The terminal zero-image generators give the kernel, while the
retained pivots give an associated-graded basis of the actual image.

For the first literal `A=1` packet, this construction closes completely.  It
produces graded image ranks `5+8+5`, small integral source combinations, and
only the spectral primes `2,3`.  It also shows why termination alone is not
the needed AFREC theorem: independent pivot payment at successive levels
overcharges the intrinsic Smith content, and the general Hadamard height of
the fraction-free transformations scales with all leading ranks.

Universal Pluecker straightening is not by itself a generating theorem for
this complex.  The first lowering relation is a nonzero constant linear
relation among specialized maximal minors, whereas the universal Pluecker
ideal has no linear part.  A uniform construction must combine Pluecker
straightening with the specialized Pascal/Krylov/factorial-path relations.

## 2. Fraction-free lowering step

Let

```text
Phi:S -> T
```

be a based map of finite free abelian groups.  Give `T` a finite increasing
weight filtration and give each current based source generator `g` the
largest weight occurring in `Phi(g)`.  At weight `h`, form the leading matrix

```text
L_h[g,alpha]=[t_alpha]Phi(g),
weight(g)=weight(t_alpha)=h.                                (2.1)
```

Let its rank be `r_h`.  Choose `r_h` generator rows and `r_h` target columns
whose square matrix `P_h` has nonzero determinant

```text
delta_h=det(P_h).                                            (2.2)
```

Retain those generator rows as the weight-`h` pivots.  For every other
weight-`h` generator with leading row `v`, define

```text
lower_h(g)=delta_h g-(v_P adj(P_h)) dot (pivot generators).  (2.3)
```

Because all leading rows lie in the rational row span of `P_h`, (2.3)
cancels the complete weight-`h` symbol, not only the selected columns.  Thus

```text
weight(Phi(lower_h(g)))<h.                                  (2.4)
```

The construction is integral.  A common gcd may be removed from (2.3) to
make the new source vector primitive; this changes the based comparison and
must be recorded among the localized factors.

## 3. Termination and localized exactness theorem

Iterate (2.1)--(2.4) from the largest weight down.  Put

```text
D_low=product_h delta_h times all declared primitive-normalization factors.
                                                                    (3.1)
```

At each stage the change from nonpivot generators to their lowering vectors
is triangular and invertible over `Z[D_low^(-1)]`.  Since a nonzero remainder
strictly loses weight, the process stops after at most

```text
max weight - min weight + 1                                (3.2)
```

stages.  The retained pivots have independent leading images at their
respective weights.  After the last stage, the source therefore has a based
localized decomposition

```text
S[D_low^(-1)] = K_low direct_sum P_low,
Phi(K_low)=0,
Phi:P_low -> A_actual[D_low^(-1)] is an isomorphism,          (3.3)
```

and the images of the weight-`h` pivots form a basis of the corresponding
associated-graded actual image.  Equivalently,

```text
0 -> K_low -> S[D_low^(-1)] -> A_actual[D_low^(-1)] -> 0     (3.4)
```

is a based filtered two-term complex and is strict.

This theorem is finite linear algebra; it does not use the impossible full
principal-Borel target.  It proves termination for every finite Roy cutoff.
It does not bound `D_low` or the Archimedean norms uniformly in the cutoff.

## 4. Complete first-packet lowering computation

Use the actual packet from the preceding audit:

```text
A=1, B=1, nodes (m,n)=(0,1),(1,1), two jets,
weights(a0,a2)=0, weights(a1,a3)=1.                          (4.1)
```

There are 53 nonzero maximal-minor chart polynomials.  Applying the fixed
lexicographic pivot rule in (2.1)--(2.4), with primitive normalization after
each lowering, gives

```text
weight  current/high  leading rank  nonzero lowered  |delta_h|
  4        53/47           5              42          118098
  3        48/48           8              29       172186884
  2        29/29           5               0       153055008.       (4.2)
```

The pivot determinants factor as

```text
118098    =2   *3^10,
172186884 =2^2 *3^16,
153055008 =2^5 *3^14.                                      (4.3)
```

Thus this deterministic based path uses

```text
product_h |delta_h|=2^8 3^40.                              (4.4)
```

The retained image basis has the exact graded ranks

```text
rank gr_4 A_actual=5,
rank gr_3 A_actual=8,
rank gr_2 A_actual=5.                                      (4.5)
```

The source coefficient maxima of the retained pivots are respectively
`1,2,12`; every retained image polynomial has coefficient maximum at most
`648`.  The nonpivot lowering steps have source coefficient maxima `6` and
`48` in the first two stages.  Hence this small packet has a fully explicit
and moderate based lowering presentation.

## 5. Smith content and repeated-pivot overpayment

For the same generated lattices at each stage, the nonzero Smith diagonals
of the leading matrices are

```text
h=4: 1,3,9,27,162,
h=3: 1,3,3,9,9,27,54,162,
h=2: 1,3,3,18,18.                                         (5.1)
```

Their determinantal contents are

```text
c_4=2*3^10,   c_3=2^2*3^16,   c_2=2^2*3^6,
product_h c_h=2^5*3^32.                                   (5.2)
```

The first two lexicographic pivots attain the intrinsic contents, but the
last pivot pays an extra factor `2^3*3^8`.  This is a concrete instance of
the repeated-chart problem: a convenient based square minor can cost more
than the full leading lattice content.  Smith bases remove that excess at
finite places, but their transformation height must still be compared in a
common basis with the adjacent endpoint.

The `2`-adic cost is therefore

```text
8 along the displayed based pivot path,
5 at the product-of-leading-contents level.                  (5.3)
```

Even this improvement is not yet an adjacent determinant-line estimate; it
only measures the three leading image lattices separately.

## 6. General height bound and its limitation

Suppose the entries of `L_h` have absolute value at most `H_h`.  Hadamard's
inequality applied to (2.2) and its cofactors gives

```text
log|delta_h| <= r_h log H_h + (r_h/2)log r_h,
log||adj(P_h)||_infinity
 <=(r_h-1)log H_h+((r_h-1)/2)log(r_h-1).                    (6.1)
```

Consequently the fraction-free lowering construction has a completely
effective height bound obtained by summing (6.1) over the active weights.
This proves finiteness and gives an algorithmic certificate, but it charges
every leading rank separately.  When the sum of the `r_h` is comparable to
the growing exterior-image rank, (6.1) is the same supercritical bulk cost
that AFREC is intended to cancel.

Thus the finite algorithm is not a uniform subcritical theorem.  A successful
all-rank result must either:

```text
(a) produce structured Pascal/factorial-path pivots whose common bulk
    determinant cancels between adjacent maps; or
(b) construct simultaneous Smith/Popov bases for M and B with a controlled
    returned boundary transformation.                              (6.2)
```

## 7. Why universal Pluecker straightening is insufficient

The first hidden class is

```text
6 Delta_0125-2 Delta_0127+2 Delta_0145
 +4 Delta_0156+Delta_0167
=-2(a0+3a2)^2(a1^2-18a3^2).                               (7.1)
```

It is a constant linear relation between the weight-four leading parts of
five specialized maximal minors.  The homogeneous ideal of the generic
Grassmannian has no linear Pluecker relations; its first relations are the
quadratic Pluecker exchanges.  Therefore (7.1) cannot be supplied by the
universal Pluecker straightening complex alone.  It arises from the
specialized orbit matrix.

This does not rule out a uniform factorial-path complex.  It specifies what
that complex must add: linear specialization syzygies generated by the
Pascal/Krylov recurrence, followed by the usual quadratic Pluecker
straightening for their products.  No all-rank finite generating theorem for
those combined syzygies is currently available.

## 8. Reduced open theorem

For the actual production boxes, construct the lowering presentation (3.3)
simultaneously for the augmented map and its boundary map so that:

```text
1. their Pascal/factorial-path bulk pivots are literally identical;
2. their common Smith and Archimedean basis changes cancel;
3. only a returned boundary block and structural collision primes remain;
4. the total remaining logarithmic height is o(N^u).                (8.1)
```

Finite termination is now proved and is not the missing point.  Uniform
simultaneous generation and subcritical common-bulk cancellation are open.

## 9. Status

```text
FINITE BASED MULTILEVEL LOWERING ALGORITHM          PROVED
TERMINATION AT EVERY FINITE CUTOFF                  PROVED
LOCALIZED STRICT ACTUAL-IMAGE PRESENTATION          PROVED
A=1 COMPLETE 5+8+5 LOWERING BASIS                   COMPUTED EXACTLY
A=1 PIVOT / SMITH / 2-ADIC COST                     COMPUTED EXACTLY
UNIVERSAL PLUECKER-ONLY GENERATION                  INSUFFICIENT
UNIFORM FACTORIAL-PATH SPECIALIZATION SYZYGIES      OPEN
SIMULTANEOUS ADJACENT COMMON-BULK HEIGHT BOUND      OPEN
FINITE-CUTOFF FREA                                  OPEN
SCHANUEL                                            NOT CLAIMED
```

## 10. Checker

Run

```text
python computations/check_afrec_based_multilevel_lowering.py
```

The checker reconstructs all 53 nonzero charts, performs the three exact
fraction-free lowering stages with the declared lexicographic pivot rule,
checks every strict weight drop, computes the Smith diagonals, and verifies
the ranks, determinant factors, coefficient maxima, and scope statements
above.  Its largest matrix is `53 x 22`.
