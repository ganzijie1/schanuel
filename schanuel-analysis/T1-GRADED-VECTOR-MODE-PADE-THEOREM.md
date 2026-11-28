# T1 associated-graded vector-mode Pade theorem

Date: 2026-11-25

## 1. Result and exact status

Put `c=B+1` and

```text
v_m=(1,2^m,2^(2m),...,2^((c-1)m))^T in Q^c.          (1)
```

The associated graded, with respect to the additive-jet flag, of the two
normalized windows in `TWO-WINDOW-JET-WEYL-FACTORIZATION.md` is governed by
the `2c` vector modes

```text
v_m exp(mz),                 0<=m<2c.                 (2)
```

This note proves the missing rank theorem for these modes.

**Theorem 1 (graded two-window Pade theorem).**  Let `A>=0` and
`q=floor(A/2)`.  The map

```text
C_(A,c): direct_sum_(m=0)^(2c-1) Q[z]_<=q
          -> (Q^c)[[z]]/(z^(A+1)),

(p_m)_m |-> sum_m v_m exp(mz)p_m(z) mod z^(A+1)       (3)
```

is onto for every `c>=1`.

Consequently every constant color target has an associated-graded
two-window representation at the sharp horizon `q=floor(A/2)`.  More
generally, a target in additive layer `d` only asks for (3) modulo
`z^(A-d+1)`, and is therefore also covered.

This is a theorem about the associated graded.  Section 6 proves why it
does **not** by itself give the filtered T1 right inverse.  No claim of a
complete T1 or Schanuel proof is made here.

## 2. Derivation from the Weyl pair

Let `W_<=r` be the additive-jet flag used in
`T1-MULTIGENERATOR-TWISTED-ZIGZAG.md`.  Every quotient

```text
gr_r W = W_<=r/W_<=r-1
```

is the color space `Q^c`.  On it, the operator `C` has diagonal block
`C_0`, the Euler operator on polynomials of degree below `c`, evaluated at
`1,2,...,2^(c-1)`.  If `v_m` is defined by (1), then

```text
C_0 v_m=m v_m,                  0<=m<c.               (4)
```

The color diagonal `D=diag(2^(cj))_(0<=j<c)` satisfies

```text
Dv_m=v_(m+c).                                            (5)
```

The exact factorization

```text
F(U)=sum_s U^s/s! L^s C^s,
G(U)=D sum_s U^s/s! L^s(C+cI)^s D^(-1)                (6)
```

therefore has the following associated-graded action.  A source vector in
additive layer `h` and color eigenmode `m` contributes to layer `h+s` by

```text
v_m m^s U^s/s!,              0<=m<2c.                 (7)
```

The first window supplies `0<=m<c`; (5) supplies `c<=m<2c` from the second.
Thus simultaneous additive and `U` displacement is encoded by (2).

There is an exact diagonal conservation law on the associated graded.  If
a source coefficient has `U`-degree `a` and additive layer `h`, put

```text
delta=a-h.                                               (8)
```

Both degrees increase by `s` in (7), so `delta` is preserved.  For a target
in layer `d` and `U`-degree zero, take `delta=-d`, write `h=d+a`, and let
`0<=a<=q`.  At output layer `d+ell` and `U`-degree `ell`, (7) becomes

```text
sum_(m=0)^(2c-1) sum_(a=0)^min(q,ell)
  v_m x_(m,a) m^(ell-a)/(ell-a)!.                     (9)
```

Equations (9), for `0<=ell<=A-d`, are exactly the Taylor coefficients of
(3).  This proves the claimed reduction, rather than merely comparing two
matrices of the same size.

## 3. The explicit block Hermite--Pade matrix

Multiplying Taylor row `ell` by `ell!` and polynomial column `a` by `1/a!`
does not change rank.  With a temporary geometric base `Q`, transpose the
resulting matrix and write its rows as `(m,a)` and columns as `(j,ell)`:

```text
M_(m,a),(j,ell)(Q)
 = Q^(jm) binom(ell,a) m^(ell-a),

0<=m<2c, 0<=a<=q, 0<=j<c, 0<=ell<=A,                 (10)
```

where the entry is zero for `ell<a`.  This is a block collocation matrix:
each fixed `(j,m)` block is the divided-derivative Hermite matrix for
ordinary polynomials, while `Q^(jm)` couples the color and mode blocks.

For odd `A=2q+1`, (10) is square of size `2c(q+1)`.  The even case will be
a row restriction of the next odd case.

## 4. Arithmetic initial-term proof

Let `Delta_(c,q)(Q)=det M(Q)` for `A=2q+1`.  It is an integer polynomial in
`Q`.  A determinant term has `Q`-degree

```text
sum jm                                                   (11)
```

over its matched row and column pairs.  There are `q+1` rows for each mode
`m` and `2q+2` columns for each color `j`.

### Lemma 2 (unique minimum transport)

The minimum of (11) assigns to color `j` precisely the two consecutive
modes

```text
m=2(c-1-j), 2(c-1-j)+1.                               (12)
```

This assignment is unique at the block level.

**Proof.**  If `m<m'` and `j<j'` occur in the same-order pairing, exchanging
the colors changes the cost by

```text
(mj+m'j')-(mj'+m'j)=(m'-m)(j'-j)>0.                  (13)
```

Every minimum is therefore anti-monotone.  The capacities force the two
smallest mode blocks onto the largest color block, the next two onto the
next color block, and so on, giving (12).  QED.

After extracting the power of `Q` prescribed by (12), the coefficient of
the lowest power factorizes, up to a global sign, into `c` determinants

```text
H_r=[binom(ell,a)m^(ell-a)]

m in {r,r+1}, 0<=a<=q, 0<=ell<=2q+1.                 (14)
```

The transpose of `H_r` evaluates every polynomial of degree at most
`2q+1`, together with its first `q` divided derivatives, at the two points
`r,r+1`.  The standard two-point confluent Vandermonde formula gives

```text
det H_r = +/-((r+1)-r)^((q+1)^2)=+/-1.               (15)
```

It follows that

```text
Delta_(c,q)(Q)=Q^E(+/-1+Q Z[Q]),                     (16)

E=(q+1) sum_(j=0)^(c-1) j(4(c-1-j)+1).              (17)
```

At `Q=2`, the parenthesis in (16) is odd.  Hence

```text
Delta_(c,q)(2) != 0.                                  (18)
```

This proves Theorem 1 when `A` is odd.

If `A=2q`, use the square matrix for `A'=2q+1`, which has the same columns.
The matrix for `A` is obtained by deleting Taylor row `2q+1` in every
color.  Since every subset of the rows of an invertible matrix is linearly
independent, it has full row rank.  This completes the proof.

The same proof works for every nonzero integer geometric base with
`|Q|>1`: choose any prime divisor of `Q`; after removing `Q^E`, (16) is a
unit modulo that prime.  It is not a theorem for arbitrary unrelated
nonzero nodes.

## 5. Why this is not just total positivity

The proof uses two structures together:

1. the anti-Monge cost `jm`, which gives a unique initial block matching;
2. the local two-point confluent Hermite determinant, which makes that
   initial coefficient primitive.

Generic total positivity would at most prove a real nonvanishing statement
after establishing sign regularity of the whole block matrix.  That
sign-regularity is neither needed nor assumed here.  In fact, already for
`c=2,A=3` the symbolic determinant contains the factor

```text
Q^4-172Q^3-90Q^2-172Q+1,
```

so a blanket assertion for all positive `Q` would be false.  The arithmetic
specialization `Q=2`, not an unproved Chebyshev analogy, is what prevents
cancellation.

## 6. Filtered lifting: exact remaining boundary

Write `C=C_0+` lower additive-flag terms.  If an off-diagonal part sends a
source layer `h` to `h'<h`, formula (6) sends

```text
delta=a-h   to   delta'=a-h'=delta+(h-h')>delta.      (19)
```

Thus the full finite system is upper triangular in `delta`, and Theorem 1
solves its first relevant diagonal.  A principal solution for a layer-`d`
target can, however, create errors in all larger `delta` grades.

Ordinary filtered-surjectivity cannot be invoked here.  For example, at a
positive grade `delta`, the available source layers are

```text
0<=h<=q-delta,
```

so its principal block has at most `2c(q-delta+1)` columns against as many
as `c(A+1)` output coordinates.  For odd `A=2q+1` and `delta=1`, it is
dimensionally incapable of being onto.  Therefore one of the following
stronger statements is still required:

1. prove that every spill term in (19) lies in the smaller reachable
   subspace at its grade; or
2. construct a coupled multi-grade homotopy whose corrections cancel before
   reaching the deficient positive grades.

This is the precise filtered-lifting lemma left by T1.  Theorem 1 removes
the previous uncertainty about the diagonal Pade rank; it does not remove
this extension class.

There is a second independent boundary.  The parity proof gives rank, but
not the balanced archimedean norm estimate required by T2.  Cofactor bounds
applied naively to (10) would pay for the full matrix size and are too large.
The barycentric conjugation and Toeplitz recurrence in
`T2-LIFTED-GRAM-LEVERAGE.md` are still needed for the metric estimate.

## 7. Methodological role and transfer

Within the RH/GRH methodology map, this theorem instantiates four reusable
ideas rather than adding one isolated rank fact:

1. **Filter before eliminating.**  The additive-jet flag exposes an exact
   conserved diagonal and turns a noncommutative Weyl pair into vector
   exponential modes.
2. **Degenerate arithmetically.**  Treating `2` as a variable `Q` makes the
   determinant accessible through its initial term; specializing modulo
   `2` certifies noncancellation.
3. **Use a unique global matching with local confluent blocks.**  The
   anti-Monge transport handles the large determinant globally, while all
   local determinants are two-point Hermite units.  This is the same broad
   paradigm as a strict associated-graded mapping cone: a global defect is
   reduced to primitive local pieces.
4. **Keep the extension obstruction visible.**  A graded isomorphism is not
   silently promoted across a filtration when later grades have deficient
   dimension.

The transferable mechanism applies to other geometric-orbit selectors with
entries `Q^(jm)` and divided jets.  It suggests a general design rule for
Schanuel auxiliary packets: arrange the node/color incidence so that one
prime-adic degeneration has a unique anti-Monge initial matching, and make
each matched block a primitive confluent interpolation problem.

For the Schanuel toolchain, the concrete contribution is now sharply
bounded:

```text
closed:  sharp q=floor(A/2) rank on the additive associated graded;
open:    filtered spill cancellation (T1);
open:    balanced minimum-norm lifting (T2);
open:    integral saturation/endpoint torsion (T3).                  (20)
```

Accordingly the toolchain has advanced, but it has not crossed the gate for
claiming a Schanuel derivation.

## 8. Reproducibility

`computations/t1_graded_vector_mode_collocation.py` builds (10), checks full
row rank at `Q=2` on a bounded exact grid, and independently verifies the
lowest exponent (17) and primitive coefficient `+/-1` for small symbolic
cases.  The proof in Sections 2--4 is uniform; the computation is only a
regression test.
