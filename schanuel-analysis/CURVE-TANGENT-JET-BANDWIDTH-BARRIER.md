# Curve-tangent recovery requires the full derivation spectrum

## 1. Operators on the coefficient box

Let

```text
E_(A,B)={P(Z,W): deg_Z P<=A, deg_W P<=B},
N=partial_Z, J=W partial_W, D=N+J.
```

On the `W^j` block, `J` is the scalar `j` and `N` is a nilpotent Jordan
operator of index `A+1`.  Thus `D` restricts to `j+N`.

After substituting

```text
Z=mU+nV, W=2^m3^n,
```

ordinary differentiation in a curve coordinate produces `N`-jets, whereas
Roy supplies `D`-jets.  A tempting way to create several small Taylor
functionals of a curve norm is therefore to recover `N` as a polynomial in
`D`.

## 2. Exact bandwidth theorem

Assume `A>=1` and `B>=1`.  If `h in Q[T]` satisfies

```text
h(D)=N on E_(A,B),                              (1)
```

then

```text
deg h >= A(B+1)+1.                              (2)
```

### Proof

On each block `j=0,...,B`, equation `(1)` says

```text
h(j+X)=X mod X^(A+1).                           (3)
```

Consequently

```text
h(j)=0,
h'(j)=1,
h^(r)(j)=0 for 2<=r<=A.
```

The polynomial `h'-1` therefore has a zero of order at least `A` at every
integer `0,...,B`.  Hence

```text
prod_(j=0)^B (T-j)^A divides h'(T)-1.           (4)
```

If `deg h < A(B+1)+1`, then `deg(h'-1)<A(B+1)`, so `(4)` forces
`h'=1`.  Thus `h=T+c`.  But `(3)` at `j=0` gives `c=0`, while `(3)` at
`j=1` gives `h(1)=0`, a contradiction.  This proves `(2)`.

Hermite interpolation also gives an `h` of degree at most
`(A+1)(B+1)-1`, so the lower bound has the correct leading product scale.

## 3. Roy parameter consequence

For the standard tuple,

```text
A about N^t0, B about N^t1,
controlled D-jet order K about N^s0,
(t0,t1,s0)=(1.2,0.5,1.25).
```

The minimum exact recovery bandwidth has scale

```text
A(B+1) about N^(t0+t1)=N^1.7,
```

strictly beyond `K=N^1.25`.  More generally Roy admissibility gives

```text
s0<u<(1+t0+t1)/2<t0+t1,
```

so this separation holds throughout the admissible region.

Therefore the first `N^s0` small invariant jets at one grid point cannot be
converted, by a polynomial functional calculus in `D`, into even the exact
ordinary tangent operator on the whole coefficient box.

## 4. Scope

This rules out the following proposed shortcut:

1. take the fixed-curve norm or resultant of a Roy-small section;
2. differentiate it repeatedly along the curve;
3. declare those Taylor columns small by rewriting curve derivatives as
   controlled `D`-jets.

The rewrite already requires the full `N^(t0+t1)` derivation spectrum.  It
also explains the one-small-functional phenomenon in the simultaneous
resultant determinant.

The theorem does not rule out recovery from many translated grid points.
Rows `D^k exp((mU+nV)D)` contain more information than same-point `D^k`
rows.  But a square multi-point evaluation determinant still has only one
Roy-small coefficient direction when built from a single auxiliary
polynomial; all complementary columns pay the usual dimension-times-height
cost.  A viable continuation must therefore produce multiple independent
small coefficient directions or a genuinely compressed complementary minor,
not merely more evaluation rows.
