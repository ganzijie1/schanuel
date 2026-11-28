# Full two-flow primitive-Plucker diagnostic

## 1. Correct Roy family

For `x=log 2`, `y=log 3`, the full two-logarithm family is

```text
q_(m,n,k)(U,V)=(D^k P_N)(mU+nV,2^m 3^n),
0<=m,n<=N^s1, 0<=k<=N^s0.
```

This is the family appearing in Roy's criterion.  The earlier optimized
one-flow slice corresponds to fixing `n=1`; it does not retain the complete
two-direction translation structure.

## 2. Mandatory exact vanishing at the origin

At `(m,n)=(0,0)`,

```text
q_(0,0,k)(x,y)=(D^kP_N)(0,1) in Z.
```

Roy smallness bounds its absolute value by `exp(-N^u)<1`.  Hence

```text
(D^kP_N)(0,1)=0,  0<=k<=N^s0.                (O)
```

This is an exact arithmetic constraint, not an asymptotic estimate.  Any
finite model that violates `(O)` is useful only for checking matrix formulas;
it is not evidence about the Roy-small regime.

The constraint is consistent with the parameter box: it imposes about
`N^s0` linear equations on about `N^(t0+t1)` coefficients, and every
admissible tuple has `s0<u<(1+t0+t1)/2<t0+t1`.

## 3. Exact experiment

`computations/two_flow_curve_quotient.py` constructs

```text
q_(m,n,k)(U,V)=D^kP(mU+nV,2^m3^n)
```

and compares the same multiplier lattice in `Z[U,V]` and in
`Z[U,V]/(G)`.  It computes Smith determinantal divisors and Gram determinants,
so the reported covolume is exactly

```text
||pl_prim(B)||_2 / ||pl_prim([B;c])||_2.
```

For `G=V^2-U-1`, generic low-degree polynomials showed only a bounded curve
advantage, which nearly vanished after adding jets.  Those samples fail `(O)`.

The corrected scan constructs primitive integer polynomials in the kernel of

```text
P -> ((D^kP)(0,1))_(0<=k<T).
```

With multiplier space `span{1,V}` the exact results are:

The integer kernel is LLL-reduced before selecting `P`; this avoids the huge
coefficient heights produced by an arbitrary rational-kernel combination.

```text
(degZ,degW,T) height grid   log covol ambient  log covol curve  log(C/A)
(2,2,5)          4   0..1       -4.022699         -4.695114      -0.672415
(2,2,5)          4   0..2       -7.833393         -8.444073      -0.610680
(3,2,7)          4   0..1       -5.054542         -6.632982      -1.578440
(3,2,7)          4   0..2       -9.195377        -10.264289      -1.068912
(3,3,10)        21   0..1      -10.129518        -11.733827      -1.604308
(3,3,10)        21   0..2      -16.031136        -17.296734      -1.265598
(4,3,12)        45   0..1      -10.621036        -14.100500      -3.479464
(4,3,12)        45   0..2      -19.526957        -20.375554      -0.848597
```

For `(degZ,degW,T)=(3,2,7)`, increasing the `U`-degree of the multiplier
space from `0` to `1` to `2` gives

```text
grid 0..1: log(C/A) = -1.578440, -2.396809, -2.456358;
grid 0..2: log(C/A) = -1.068912, -2.085426, -2.187267.
```

The gain therefore saturates rapidly in this sample.  Increasing the grid can
even reduce it.  This is evidence against a naive monotone oversampling law,
not a proof that every weighted or origin-filtered exterior construction
fails.

Thus enforcing the exact origin constraints prevents the curve effect from
uniformly disappearing in these samples.  It still does not establish an
asymptotic gain: the models are not Roy-small at the nonzero grid points, and
their absolute quotient covolumes are small rather than the exponentially
large covolumes forced by Roy evaluation.

## 4. What remains to prove

The experiment supports testing an origin-filtered exterior estimate, not a
generic curve Hilbert-function estimate.  Let

```text
F_T={P : (D^kP)(0,1)=0 for 0<=k<T}.
```

The precise question is whether, for `P in F_T`, the two commuting discrete
flows

```text
T_2 P(Z,W)=P(Z+U,2W),
T_3 P(Z,W)=P(Z+V,3W)
```

and reduction modulo `G(U,V)` force a nontrivial common exterior divisor or
a quotient-slope cancellation in the adjacent primitive Plucker vectors.
The required saving must be on the logarithmic scale `N^u`; a fixed-factor
or `O(log N)` saving is irrelevant.

Two regression tests remain mandatory:

1. the derivation Hankel determinant shows that the raw `D`-jet spectrum has
   rank greater than `N^s0/2`, so the argument may not invent a spectral rank
   drop; and
2. the evaluation projection gives
   `log covol(Q_E)>=N^u-O_G(E+log s)`, so any upper bound must use both `G`
   and the origin filtration essentially.

No subcritical upper bound has yet been proved.
