# Ax--Schanuel excludes low-dimensional radial obstructions

## 1. The radial exponential curve

Let `c=(c_1,...,c_m)` be `Q`-linearly independent and put

```text
gamma_c(t)=(t c_1,...,t c_m,
            exp(t c_1),...,exp(t c_m))          (1.1)
```

in `G_a^m x G_m^m`.  The radial vector field

```text
R=sum_i x_i(partial_(x_i)+y_i partial_(y_i))    (1.2)
```

has the same trajectories after the change of parameter `t=exp(s)`:

```text
x_i(s)=exp(s)c_i,
y_i(s)=exp(exp(s)c_i).                          (1.3)
```

### THEOREM 1.1 -- RADIAL-AX DIMENSION GAP

The Zariski closure of `gamma_c` over `C` has dimension at least `m+1`.
Consequently, if an algebraic `R`-stable subvariety `Z` contains
`(c,exp(c))`, then

```text
dim Z>=m+1.                                     (1.4)
```

### Proof

Work in the differential field `C(t)` with constants `C` and derivation
`d/dt`.  Put `z_i=c_i t`.  If

```text
sum_i q_i z_i in C,       q_i in Q,
```

then differentiation gives `sum_i q_i c_i=0`; rational independence of
the `c_i` forces every `q_i=0`.  Thus the classes of the `z_i` modulo the
constant field have `Q`-linear dimension `m`.

Ax's differential Schanuel theorem applied to

```text
z_i=c_i t,       y_i=exp(z_i)
```

gives

```text
trdeg_C C(z_1,...,z_m,y_1,...,y_m)>=m+1.        (1.5)
```

This transcendence degree is the dimension of the Zariski closure of
(1.1), proving the first assertion.

If `Z` is `R`-stable and contains `(c,exp(c))`, the local analytic flow of
`R` through that point lies in `Z`.  By (1.3), it contains a nonempty open
piece of (1.1), so `Z` contains its Zariski closure.  Equation (1.4)
follows.

## 2. Application to a minimal counterexample

For a minimal Schanuel counterexample of arity `m`, the additive tuple is
`Q`-linearly independent and

```text
W=Zcl_Qbar(c,exp(c)),       dim W=m-1.           (2.1)
```

Theorem 1.1 creates a two-dimensional gap:

```text
dim W=m-1,
dim(any R-stable Z containing W)>=m+1.           (2.2)
```

In particular there is no `R`-stable algebraic variety of dimension `m`
containing `W`.

This is stronger than merely excluding rational hyperplanes and does not
require classifying every radial differential prime as in note 52.

## 3. Revised homology dichotomy

The normal-cone program of note 71 proposed the alternative

```text
anchor-normal resolution,
or a proper R-stable algebraic obstruction containing W.          (3.1)
```

The word `proper` is too weak: an `R`-stable hypersurface can have dimension
`2m-1`, which Theorem 1.1 does not exclude.  The useful sharpened target is:

### TARGET LOW-DIMENSIONAL-HOMOLOGY-OBSTRUCTION

If the pointed radial jet complex fails anchor normality, construct an
`R`-stable algebraic subvariety `Z` such that

```text
W subset Z,       dim Z<=m.                     (3.2)
```

Theorem 1.1 then rules out the obstruction and forces the anchor-normal
branch.

## 4. Why dimension `m` is the natural bound

The support `W` has dimension `m-1`.  A terminal class supported on the
zero section of the relative normal cone is finite over `W`.  Flowing that
support by the one-dimensional radial vector field produces a set of
dimension at most

```text
dim W+1=m.                                      (4.1)
```

Thus (3.2) follows if one proves that every unpaired terminal homology class
is supported on the zero section (or, equivalently, is torsion over the
positive normal-degree parameters).  This is exactly what happens in the
rank-two A3 model: notes 144--148 remove all boundary and positive-normal-
degree homology, leaving only the vertex term.

The general all-arity replacement is therefore more precise than the
former `NORMAL-CONE-ANCHOR` target:

### TARGET VERTEX-SUPPORT-OR-PAIRING

For the relative radial Rees complex attached to a minimal counterexample,
prove that either

1. the canonical-module pairing makes the anchor terminal class nonzero; or
2. the unpaired homology is supported on the zero section of the normal
   cone.

Alternative 2 gives (3.2) after radial saturation and is impossible by
Theorem 1.1.  Hence alternative 1 yields radial anchor separation.

## 5. Scope

Theorem 1.1 is an unconditional consequence of differential Ax--Schanuel;
it does not use numerical Schanuel.  The vertex-support assertion is still
unproved in general.  It is now the exact geometric bridge required to
turn the proved rank-two boundary calculations into the all-arity
exceptional-intersection argument.
