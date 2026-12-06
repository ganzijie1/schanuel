# Colon filtration of the directional jet scheme

## 1. A transverse grid equation raises the jet level

Let `A=K[s,t]`, `I=(F(s),G(t))`, and

```text
I_[U]={P:D^bP in I for 0<=b<=U},
D=alpha partial_s+beta partial_t.
```

Assume `alpha!=0`, so the vertical-grid equation `F(s)` changes to first
order along every directional jet.

### PROPOSITION 1.1

For `U>=1`,

```text
I_[U]:F(s)=I_[U-1],              I_[U]+(F(s))=I.          (1.1)
```

### Proof

All ideals involved are supported on the grid, so it is enough to work at
a grid point.  In regular parameters `x,y` with `D=partial_x`,

```text
I_[U]=(y,x^(U+1)).                                        (1.2)
```

Since `alpha!=0` and `F` has a simple root, locally

```text
F(s)=u x+v y+terms of order >=2,          u!=0.           (1.3)
```

Modulo `y`, this is `x` times a unit.  Therefore

```text
(y,x^(U+1)):F(s)=(y,x^U),
(y,x^(U+1))+(F(s))=(x,y).                                 (1.4)
```

These are respectively `(I_[U-1])_p` and `I_p`. `square`

If `alpha=0`, invertibility forces `beta!=0` and the identical statement
holds with `G(t)`.

## 2. Exact layer sequence

Proposition 1.1 gives

```text
0 -> A/I_[U-1] --times F(s)--> A/I_[U] -> A/I -> 0.       (2.1)
```

With total-degree filtrations the left map has shift `n`.  Iterating shows
that the length `(U+1)n^2` quotient is assembled from `U+1` copies of the
simple grid algebra, with one degree-`n` shift per layer.

This gives a structural explanation for the radial terminal scale

```text
(U+1)n.                                                    (2.2)
```

It also supplies a route to an integral construction: in a falling-
factorial basis, multiplication by `F(s)` is triangular and does not require
inverting the full grid Vandermonde determinant.

## 3. Why this is not yet rectangle injectivity

The exact sequence is adapted to the original grid coordinates `s,t`,
whereas the collision matrix is filtered by the oblique radial/tangent
coordinates `x,y`.  The polynomial `F(s)` has degree `n` in both `x` and
`y` after a general frame change.  Consequently (2.1) proves the correct
one-parameter regularity but does not automatically preserve the rectangle

```text
deg_x<T,                deg_y<n.                           (3.1)
```

The remaining presaturation theorem is precisely a filtered strictness
statement for (2.1): before the last radial layer, the oblique rectangle
must meet each new grid layer in maximal rank.

## 4. Revised division strategy

Rather than divide directly by the large root-retraction polynomial, one
can now proceed layer by layer:

1. use the coefficient-gap theorem of note 258 on the terminal copy
   `A/I`;
2. lift through (2.1) by divided Newton multiplication with `F(s)`;
3. track the oblique `x,y` bifiltration by a two-term Rees module; and
4. prove that any failure of strictness is confined to the final `n-1`
   radial rows, where the known terminal exceptional factors live.

The algebraic object to compute is therefore the Rees-module extension
class of (2.1), not the full maximal-minor ideal at once.  A unitriangular
splitting of its strict truncations would prove Target 2.1 of note 257 and
would have the required arithmetic content automatically.
