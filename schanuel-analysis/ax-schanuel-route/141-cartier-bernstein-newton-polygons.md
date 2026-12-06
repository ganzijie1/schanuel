# Cartier--Bernstein Newton polygons

## 1. Amplitude triangle on the double cover

For a source column put

```text
d_x=L+r+e,       d_y=L+r-e.                     (1.1)
```

The amplitude constraints are equivalent to

```text
0<=d_x,d_y<=2L,
d_x+d_y>=2L,
d_x=d_y mod 2.                                  (1.2)
```

Indeed `r=(d_x+d_y)/2-L` and `e=(d_x-d_y)/2`; then
`r+|e|=max(d_x,d_y)-L`.  Thus the amplitude source is exactly the
upper-right parity triangle in the `2L` square.

At amplitude order zero, the separated cover factors have leading powers

```text
I_0=d_x+2k,       J_0=d_y+2 ell.                (1.3)
```

## 2. Exact Cartier coordinate

Modulo three the scaled tangent kernel satisfies

```text
H(U)=1-U H(U)^3.                                (2.1)
```

Set `S=1-H(U)`.  Then

```text
U=S/(1-S)^3.                                    (2.2)
```

Since `S=U+O(U^2)`, this is an invertible formal coordinate.  In a fixed
cover residue `i=I_0 mod 4`, put

```text
p=(I_0-i)/4.                                    (2.3)
```

The one-variable column becomes

```text
U^p H(U)^k = S^p(1-S)^(k-3p).                  (2.4)
```

After multiplying every column in one residue block by the same unit power
of `1-S`, all exponents in (2.4) are nonnegative.  The same construction in
the second coordinate uses `T=1-H(V)`.

## 3. Complete Bernstein fibres

Fix `d_x` and residue `i`.  There is a unique `epsilon in {0,1}` such that

```text
d_x+2 epsilon=i mod 4,
k=epsilon+2j.                                   (3.1)
```

Write

```text
p=p_0+j,
k-3p=epsilon-3p_0-j.                            (3.2)
```

Here `0<=j<=J`, where `J=L` for `epsilon=0` and `J=L-1` for
`epsilon=1`.  After the common normalization, `p+A` is independent of
`j`.  Consequently the whole frequency fibre is

```text
S^a(1-S)^b span{S^j(1-S)^(J-j):0<=j<=J}
 =S^a(1-S)^b K[S]_(<=J).                       (3.3)
```

Thus no sporadic Cartier coefficients remain: every fibre is a complete
Bernstein basis with prescribed vanishing at `S=0,1`.  Tensoring (3.3) in
the two coordinates and summing over the parity triangle (1.2) gives the
entire leading Cartier image as a sum of boundary-vanishing section spaces
on `P^1 x P^1`.

## 4. Newton polygons and their lattice counts

There are eight nonempty residue blocks `(i,j)` because `i` and `j` have
the same parity.  The union of the rectangular supports of (3.3) has a
convex lattice polygon `P_ij(L)`.  Linear optimization on (1.2), split by
the two choices of `epsilon`, gives the following lattice-point counts.

For `L=2m`:

```text
(0,0): (41m^2+13m+2)/2
(0,2),(2,0): (41m^2+5m)/2
(1,1): (41m^2-19m+2)/2
(1,3),(3,1): (41m^2-15m+2)/2
(2,2): (41m^2-m)/2
(3,3): (41m^2-13m+2)/2.                       (4.1)
```

For `L=2m+1`:

```text
(0,0): (41m^2+43m+10)/2
(0,2),(2,0): (41m^2+47m+14)/2
(1,1): (41m^2+33m+8)/2
(1,3),(3,1): (41m^2+25m+4)/2
(2,2): (41m^2+49m+16)/2
(3,3): (41m^2+19m+2)/2.                       (4.2)
```

These formulas follow either by summing the vertical lattice intervals or
by Pick's theorem.  In both parities their sum simplifies to

```text
# union_(i,j) (P_ij(L) intersect Z^2)
 =41L^2-10L+5.                                  (4.3)
```

## 5. Exact computational identification

The checker

```text
tools/analyze-cartier-rational-span.py           (5.1)
```

constructs the normalized Bernstein sections over `F_3`, row-reduces them,
and compares their standard monomials with the support polygons.  For every
block through `L=10` it finds:

```text
RREF pivot monomials = P_ij(L) intersect Z^2.   (5.2)
```

Every vertical pivot section is an interval and its convex hull equals the
convex hull of the full column support.  The resulting total dimensions are

```text
L=2,...,10:
149,344,621,980,1421,1944,2549,3236,4005,       (5.3)
```

exactly (4.3).  The independent leading-terminal checker gives the same
ranks through `L=6`.  At `L=1`, the rational source span has dimension 36
but the selected leading terminal truncation has rank 30; this is the small
boundary exception already measured by its six length-one Smith strings.

## 6. Resolution by cumulative flags

The target below is proved in note 142 by cumulative endpoint flags:

For every `L>=2` and every residue block, the sum of the tensor
Bernstein spaces (3.3), indexed by (1.2), is the full monomial space on
`P_ij(L)`.

The proof uses the two complete endpoint flags

```text
S^a(1-S)^b K[S]_(<=J),
T^c(1-T)^d K[T]_(<=K),                          (6.1)
```

and induction across the Ferrers boundary of (1.2).  Successive fibres
change one endpoint vanishing order at a time, so their quotients are
one-dimensional boundary evaluations.  Tensoring these quotients should
add exactly one new monomial for every lattice point in the polygon.

This turns the first Cartier page from an automatic-series rank problem into
an exact toric Hilbert-function theorem and proves the closed unit-factor
count (4.3) for all degrees.  It does not prove termination of the higher
mixed-characteristic Smith strings.
