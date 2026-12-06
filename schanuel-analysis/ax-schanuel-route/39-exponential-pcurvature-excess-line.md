# Exponential p-curvature on the excess line

> **Correction (note 41).** The p-curvature and excess-rank theorems below
> remain valid, but the proposed search for a primitive lift in Sections
> 4--7 is superseded. The integral unit map `D_i -> E_i mod F` already lifts
> p-curvature with determinant one, so it identifies the excess direction
> but contributes no p-adic divisibility. The only baseline p-factor is
> dilation on the excess line, and that factor is archimedean-critical.

## 1. The rationally anchored exponential foliation

On

```
G=G_a^m x G_m^m
```

with coordinates `(x_i,y_i)`, let `F` be the rank-`m` algebraic foliation
spanned by the commuting vector fields

```
D_i = partial_(x_i)+y_i partial_(y_i).
```

The complex leaf through the rational point `(0,1)` is the exponential
graph. Thus the analytic object has a number-field rational anchor even
though a hypothetical counterexample point on the leaf is transcendental.

## 2. Exact p-curvature

Let `A_i=partial_(x_i)` and `E_i=y_i partial_(y_i)`. In characteristic `p`,

```
A_i^p=0,
E_i^p=E_i,
[A_i,E_i]=0.
```

Therefore

```
D_i^p=E_i.
```

Modulo `F`, the classes of the `E_i` form a basis of `T_G/F`: if a linear
combination of them lies in `F`, comparison of the additive components
forces every coefficient to vanish. Hence the p-curvature map

```
psi_p : F^(p) -> T_G/F,
D_i^(p) |-> E_i mod F,
```

is an isomorphism at every good prime.

### THEOREM 2.1 (maximal exponential p-curvature)

The exponential foliation is maximally non-p-closed: its p-curvature has
rank `m`, equal to the codimension of the foliation.

This is why Bost's algebraicity theorem for p-closed Liouville leaves does
not apply. Its arithmetic hypothesis points in the opposite direction.

## 3. Projection to an exceptional intersection

Let `W` be smooth of dimension `r` at an isolated transverse intersection
point with the exponential leaf. Put

```
E = T_G/(T_W+F).
```

Then `dim E=m-r`. The quotient map `T_G/F -> E` is surjective. Composing it
with `psi_p` gives

```
psi_(p,W) : F^(p) -> E.
```

### THEOREM 3.1 (p-curvature realizes the Schanuel defect)

At every good reduction where the tangent spaces retain the expected
dimensions,

```
rank psi_(p,W)=m-r,
dim ker psi_(p,W)=r.
```

### Proof

The first arrow `psi_p` is an isomorphism and the second arrow is the
canonical surjection onto `T_G/(T_W+F)`. The rank and kernel dimensions
follow. QED.

For a minimal counterexample, `r=m-1`; consequently `E` is a line and
`psi_(p,W)` is a nonzero rank-one quotient at every good prime. This is an
intrinsic version of the finite defect. It uses neither a Vandermonde matrix
nor a choice of Fermat coordinates.

## 4. Relation to the earlier constructions

The closed-point Fermat jets are coordinate expressions of iterated
Frobenius near the same nonzero p-curvature quotient. The excess determinant
line in note 25 is its characteristic-zero target. Thus the desired bridge
can be stated without comparing unrelated matrices:

```
projected p-curvature quotient in characteristic p
        -> integral/crystalline lift on det(E)
        -> multicenter complex norm on the same det(E).
```

The first arrow is the hard one. The ordinary lift expands
`(X+Y)^p-X^p-Y^p` and pays the `p log 2` height barrier of note 27. Fixed
prime Witt iteration pays the exponential denominator/height barriers of
notes 28--29. These failures are now seen as failed lifts of the same
rank-one p-curvature quotient, rather than unrelated no-go examples.

## 5. Why the absolute norm cannot repair the lift

Taking an absolute norm over all closed `F_q` points turns the local quotient
into the integral polynomial of note 36. The content floor of note 38 then
forces its archimedean coefficient norm to pay the entire finite gain.

Keeping the determinant relative to `W` retains the complex germ, but the
Fermat locus consists of closed points of the special fibre, of codimension
`r+1` in the arithmetic model, not a vertical divisor. Intersecting down to
an arithmetic degree averages the archimedean term over `W(C)` and again
loses the distinguished point. This is the precise localization trilemma:

1. absolute norm gives divisibility but loses the point;
2. relative determinant keeps the point but has no vertical divisor;
3. intersection to a scalar restores the global average and the content
   floor.

## 6. TARGET RANK-ONE-PCURVATURE-SLOPE

Construct a determinant complex on the excess line satisfying all of:

1. its reduction realizes `psi_(p,W)` or a divided-power iterate without an
   ordinary binomial lift;
2. its integral saturation cost is strictly smaller than its projected
   p-curvature order;
3. it is transported along the rationally anchored exponential leaf from
   `(0,1)` to a coordinatewise dilation packet of the exceptional point;
4. a two-radius analytic estimate supplies positive-capacity weight to that
   packet while retaining the same determinant line;
5. its first nonzero jet lies within the explicit
   `B(D+1)-1` zero-estimate range of note 26;
6. all closed-point intersections, endpoint metrics, and lattice covolumes
   appear once in the slope ledger.

This target is narrower than the earlier generic `RECTANGULAR-KERNEL`: the
finite object is now the canonical rank-one quotient of exponential
p-curvature, and the characteristic-zero object is the already identified
excess line.

## 7. Current boundary

The geometric identification of defect with projected p-curvature is exact.
No existing Bost algebraicity theorem supplies clause 2 or 4: the standard
theorem assumes vanishing p-curvature at a number-field rational point,
whereas the Schanuel defect produces a nonzero quotient at a transcendental
intersection point. The next viable technologies are a primitive
crystalline/divided-power lift of this quotient or a determinant-level
multicenter construction that bypasses termwise Frobenius lifting.
