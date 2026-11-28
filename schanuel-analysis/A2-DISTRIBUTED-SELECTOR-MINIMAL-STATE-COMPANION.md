# The `A=2` distributed selector: minimal-state companion reduction

Date: 2026-11-26

## 0. Result and limitation

Let `K=A+1`, take the base nodes `m=0,...,B`, and append `s` nodes, where
`s=1` means `L=B+2` and `s=2` means `L=B+3`.  This note proves, for every
`B`, an exact reduction of polynomial right-unimodularity:

```text
the original (A+1)(B+1)-row selector is right-unimodular
  <=> an A(B+1)-row Schur polynomial matrix is right-unimodular.
```

For `A=2`, the reduced matrix is displayed explicitly as a quadratic
two-layer system.  A fixed two-block companion construction then converts
right-unimodularity into a generalized Hautus condition for a linear pencil.

This is an all-`B` reduction, not an all-`B` controllability theorem.  The
quadratic coefficient contains a finite-section commutator that is not
Toeplitz already at `B=1`.  The appended-node inputs are polynomial in the
spectral parameter, so the result is not the ordinary PBH criterion for one
constant pair `(A,B)`.  Right-unimodularity for all `B` remains open.

Here "minimal-state" means that the maximal explicit, parameter-independent
identity feedthrough block has been removed.  No claim of absolute
McMillan-minimality under arbitrary polynomial system equivalence is made.

## 1. General `A`: the first state reduction

Put `n=B+1`, `q_j=2^j`, and

```text
V_(j,m)=q_j^m,       M=diag(0,...,B),
J=diag(0,...,B),     T=V M V^(-1).
```

We use ordinary derivative rows, obtained from Taylor-coefficient rows by
multiplying additive row `r` by `r!`.  This constant rational rescaling does
not affect right-unimodularity.

Order rows first by additive order `r` and columns first by jet order `k`.
On the `B+1` base nodes, right multiplication of every node block by
`V^(-1)` changes the `(r,k)` block to

```text
H_(r,k)(U)
 = sum_(a=0)^min(r,k)
     binom(r,a) (k)_a U^(r-a) J^(k-a) T^(r-a),          (1.1)
```

where `(k)_a=k(k-1)...(k-a+1)`.  In particular,

```text
H_(0,k)=J^k,               H_(r,0)=U^r T^r.
```

The `(0,0)` block is `I_n`.  Subtracting `U^r T^r` times block row zero
from block row `r` eliminates the entire `k=0` column below it.  Deleting
that identity pivot leaves an `An x An` polynomial matrix `R_A(U)` of degree
at most `A`.

At `U=0`, its `(r,k)` block, `1<=r,k<=A`, is

```text
(k)_r J^(k-r)  if r<=k, and 0 otherwise.               (1.2)
```

It is block upper triangular with diagonal blocks `r! I_n`.  Hence
`R_A(0)` is invertible.  For each appended node the same row operations
produce `A+1` additional columns.  If their matrix is `Gamma_(A,s)(U)`, then

```text
H_(B+1+s,A+1)(U) is right-unimodular over Q[U]
  <=> F_(A,B,s)(U)=[R_A(U) | Gamma_(A,s)(U)]
      is right-unimodular.                              (1.3)
```

This proves the general state reduction.  Its state count is `A(B+1)`, not
`(A+1)(B+1)`, and its polynomial bandwidth is `A+1` coefficient blocks.

## 2. `A=2`: exact quadratic base system

For `A=2`, before eliminating the identity pivot, the normalized base square
matrix is

```text
[ I          J                 J^2                    ]
[ U T        I+U J T           2J+U J^2 T             ]
[ U^2 T^2    2U T+U^2 J T^2   2I+4U J T+U^2 J^2 T^2 ]. (2.1)
```

After the pivot elimination, perform the polynomial column operation

```text
column(k=2) <- column(k=2)-column(k=1) 2J
```

and then the polynomial block-row operation

```text
row(r=2) <- row(r=2)-2U T row(r=1).
```

Define

```text
C = J T-T J,
G = J^2 T-2J T J+T J^2,
P = J T^2-2T J T+T^2 J,
Q = J^2 T^2-2J T^2 J+T^2 J^2-2T G.                    (2.2)
```

The reduced `2n x 2n` base matrix is exactly

```text
R_B(U) = [ I+U C       U G                         ] . (2.3)
         [ U^2 P       2I+4U C+U^2 Q              ]
```

All operations used above are unimodular over `Q[U]`.  Therefore (2.3) is
an identity in `B`, not a bounded experiment.

## 3. Closed appended-node inputs

For an appended node `m>=n`, put

```text
v_m=(q_0^m,...,q_(n-1)^m)^t,      W_m=mI-T.
```

After the same row operations as in Section 2, but without changing the
three appended columns, the column belonging to jet `k=0,1,2` is

```text
gamma_(m,k)(U)
 = [ k J^(k-1)v_m + U W_m J^k v_m                         ] , (3.1)
   [ k(k-1)J^(k-2)v_m + 2kU W_m J^(k-1)v_m
                            + U^2 W_m^2 J^k v_m            ]
```

with terms having negative powers of `J` interpreted as zero.  Thus

```text
Gamma_(B,1) = [gamma_(n,0),gamma_(n,1),gamma_(n,2)],
Gamma_(B,2) = [Gamma_(B,1),
               gamma_(n+1,0),gamma_(n+1,1),gamma_(n+1,2)]. (3.2)
```

Combining (1.3), (2.3), and (3.2) gives the promised exact targets:

```text
L=B+2: F_(B,1)(U)=[R_B(U) | Gamma_(B,1)(U)],
L=B+3: F_(B,2)(U)=[R_B(U) | Gamma_(B,2)(U)].             (3.3)
```

They have respectively `2n x (2n+3)` and `2n x (2n+6)` entries, all of
degree at most two.

## 4. Fixed companion/Hautus linearization

The following construction removes the polynomial degree without scanning
minors.  Write either matrix in (3.3) as

```text
F(U)=F_0+U F_1+U^2 F_2,       F_i in Mat_(d x p)(Q),
d=2n,                         p=d+3s.
```

Define the fixed two-block companion pencil

```text
L_F(U) = [ U I_p       -I_p        ] .                   (4.1)
         [ F_0         F_1+U F_2   ]
```

It has `p+d` rows and `2p` columns.  A left null vector `(alpha,beta)` at
`U=lambda` satisfies

```text
lambda alpha+beta F_0=0,
-alpha+beta(F_1+lambda F_2)=0,
```

and hence `beta F(lambda)=0`.  Conversely every left null vector of
`F(lambda)` gives one of `L_F(lambda)`.  Therefore, for every `B` and both
`s=1,2`,

```text
rank F(lambda)=d for every lambda in Qbar
  <=> rank L_F(lambda)=p+d for every lambda in Qbar.      (4.2)
```

Since `Q[U]` is a PID, (4.2) is equivalent to the maximal minors of `F`
generating the unit ideal, hence to a polynomial right inverse.  This is a
generalized Hautus/left-prime pencil criterion with a fixed two-block
companion pattern.

Coefficientwise solution of `F(U)X(U)=I_d` is equivalently a lower
block-Toeplitz convolution with the three fixed diagonals `F_0,F_1,F_2`.
However, no uniform bound for the required convolution horizon follows from
(4.2).  Such a bound is a right-minimal-index theorem, not a finite rank
scan.

## 5. Why the `A=1` Toeplitz PBH proof does not repeat

Let

```text
Pi(X)=product_(r=0)^(n-1)(X-q_r),
z_j=q_j Pi'(q_j),          Z=diag(z_0,...,z_(n-1)).
```

As in the `A=1` reduction,

```text
(Z^(-1) C Z)_(i,j) = (i-j)/(2^(i-j)-1),
(Z^(-1) G Z)_(i,j) = (i-j)^2/(2^(i-j)-1)                (5.1)
```

off the diagonal, with zero diagonal.  Thus `C` and `G` become Toeplitz.
The new quadratic commutator does not:

```text
B=1:  Z^(-1) P Z = [ 4   6 ] .                          (5.2)
                       [-3  -4]
```

Its diagonal is not constant.  For `B=2`, the same failure occurs for both
`P` and `Q`.  Hence the natural Vandermonde/Lagrange conjugation does not turn
(2.3) into a pure `2 x 2` block Toeplitz polynomial whose scalar symbol could
be tested once and for all.

There are two precise new obstructions relative to `A=1`:

1. the spectral problem is quadratic and its second-order finite-section
   commutators retain boundary dependence;
2. the rescue columns (3.1) depend on `U`, so companion linearization gives a
   left-prime descriptor pencil, not ordinary controllability of one state
   matrix by a constant input vector.

An alternative conjugation could conceivably expose a smaller displacement
structure.  Equation (5.2) rules out only the direct extension of the `A=1`
Toeplitz conjugation; it is not a no-go theorem for all structured reductions.

## 6. What is and is not proved for `L=B+2,B+3`

Proved for every `B`:

```text
original selector right-unimodular
 <=> quadratic reduced matrix (3.3) right-unimodular
 <=> companion pencil (4.1) has full row rank at every finite lambda.
```

Not proved:

- full row rank in (4.2) for every `B` when `s=1` or `s=2`;
- a uniform bound on the right minimal indices;
- a balanced-height bound for the resulting polynomial right inverse.

The earlier computations at small `B` remain evidence only.  In particular,
checking coprimality of finitely many maximal minors for finitely many `B`
does not prove the all-`B` companion pencil left-prime.

## 7. Next exact target

The smallest proof-bearing target is now:

> Prove that the companion pencil `L_(F_(B,1))` is left-prime for every
> `B`, or identify an explicit left eigenvector obstruction; if one extra
> node fails, repeat for `F_(B,2)`.  The proof must use the displacement or
> boundary recurrence of `(C,G,P,Q)` and the explicit inputs (3.1), not a
> bounded minor scan.

If left primeness holds, a separate block-Toeplitz minimal-index estimate is
still required to bound the degree and height of a right inverse.  This note
does not prove the distributed-selector theorem or Schanuel's conjecture.
