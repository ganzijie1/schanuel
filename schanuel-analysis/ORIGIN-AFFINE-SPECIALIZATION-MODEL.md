# Exact origin filtration with a prescribed specialization

## 1. A solvable model of the affine certificate coset

Let

```text
D=partial_Z+W partial_W,
deg_Z P<=A,  deg_W P<=B,
```

and fix an integer `c>=2`.  Consider the affine system

```text
(D^kP)(0,1)=0,  0<=k<T,
P(Z,c)=1.                                        (1)
```

The first line says that

```text
f(z)=P(z,exp z)
```

has a zero of order at least `T` at the origin.  The second line prescribes a
nonzero affine image, exactly as in the certificate quotient but before
introducing the hypothetical curve.

For the fixed Roy node `c=2`, exact HNF computations show that, whenever the
combined system has the expected rational rank in the tested range, the
image of the primitive origin kernel under `P -> P(Z,2)` is the full lattice
`Z[Z]_(<=A)`: every diagonal factor of its row-HNF basis is one.  Thus the
constant class exists integrally and has no finite-place Smith obstruction.

This saturation is special to `c=2`.  If `c>2`, the first origin condition
gives `P(0,1)=0`, and therefore

```text
P(0,c)=0 mod (c-1).
```

The constant class one is then absent from the integral image.  Exact HNF
computations recover powers of `c-1` on the image diagonal.  Choosing the
available grid node `c=2` removes this finite-place factor and isolates the
archimedean obstruction.

## 2. The hidden pole

The identity `P(Z,c)=1` is equivalent over `Z[Z,W]` to

```text
P(Z,W)=1+(W-c)Q(Z,W).                            (2)
```

Combining `(2)` with the origin vanishing condition shows that

```text
Q(z,exp z)
```

agrees to order `T-1` at zero with

```text
1/(c-exp z).                                     (3)
```

The nearest positive singularity of `(3)` is `z=log c`.  This analytic pole,
not an integer saturation index, forces the affine lift to have large
coefficients.

## 3. Uniform coefficient lower bound

Let `H(P)` be the maximum absolute coefficient and put

```text
a=log c.
```

For `R>max(1,a)`, the elementary circle bound is

```text
max_(|z|=R)|f(z)|
 <= H(P)(A+1)(B+1) R^A exp(BR).                 (4)
```

Since `ord_0 f>=T` and `f(a)=P(a,c)=1`, Schwarz's lemma applied to
`f(z)/z^T` gives

```text
1 <= (a/R)^T max_(|z|=R)|f(z)|.                 (5)
```

Consequently every solution of `(1)` satisfies

```text
log H(P)
 >= T log(R/a)-BR-A log R-log((A+1)(B+1)).      (6)
```

If `T>2Ba`, take `R=T/(2B)` to obtain

```text
log H(P)
 >= T log(T/(2Ba))-T/2
    -A log(T/(2B))-O(log(AB)).                  (7)
```

This lower bound applies to the shortest representative of the affine
coset, not just to the HNF representative.

## 4. Roy scale

The origin filtration giving disk smallness uses

```text
T=N^(u+o(1))/log N,
A=N^(t0+o(1)),
B=N^(t1+o(1)),
log c<=N^(s1+o(1)).
```

Because

```text
u>s1+t1,  u>t0,
```

formula `(7)` yields

```text
log H(P)
 >= (u-s1-t1-o(1)) N^u.                        (8)
```

For the saturated fixed node `c=2`, the sharper form is

```text
log H(P) >= (u-t1-o(1)) N^u.                   (9)
```

This is far above the allowed auxiliary height `exp(N)`, since `u>1`.
Therefore no relation-free affine Siegel lemma can put the constant class
inside the Waldschmidt short body.

## 5. Interpretation for the curve certificate

The model separates the two components of the current obstruction:

- the finite-place image lattice may already be primitive;
- the archimedean covering radius of its nonzero affine class is nevertheless
  `exp(N^u)`-large because the class forces value one at a point inside the
  smallness disk.

This matches the exact Smith--Gram experiments for the two-flow curve
packet, where the curve advantage was entirely in the Gram term.  A
successful use of `G(x,y)=0` must genuinely lower this archimedean covering
radius; improving Smith saturation cannot suffice.
