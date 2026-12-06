# Determinant conservation across a Cartier comparison

## 1. A direct comparison must pay the full rank-defect cost

The mismatch in `23-prank-vandermonde-mismatch.md` cannot be repaired by an
unrecorded change of basis. Determinant functoriality forces the comparison
itself to carry the missing valuation.

### THEOREM 1.1 (comparison-cost lower bound)

Let `V` be a discrete valuation ring with fraction field `K` and uniformizer
`pi`. Let `M,N` be square `N_0` by `N_0` matrices over `V`. Assume

```text
det(M) is a unit,
rank(N mod pi)<=R,
```

and over `K` write

```text
N=A M B
```

with `A,B` invertible. Then

```text
v_pi(det A)+v_pi(det B)>=N_0-R.
```

### Proof

Taking determinants gives

```text
v_pi(det N)=v_pi(det A)+v_pi(det M)+v_pi(det B).
```

The middle term is zero. The Smith rank-defect bound gives
`v_pi(det N)>=N_0-R`. QED.

The same statement holds for an isomorphism between determinant lines of
perfect complexes: its valuation is the difference of the torsion Euler
characteristics. Passing to a filtration or spectral sequence cannot erase
this term; it merely relocates it.

## 2. Exact cancellation of the apparent gain

For the Frobenius packet,

```text
N_0=p^(nm),  R=p^(nr).
```

The Cartier matrix promises Smith valuation `N_0-R`. But if the complex
power-evaluation determinant has unit reduction, Theorem 1.1 says that a
comparison with the Cartier matrix costs at least the same `N_0-R`. Treating
the comparison as a unit would count one valuation twice.

The model example is

```text
M=I,
N=diag(1,...,1,pi,...,pi),
```

with `R` unit entries and `N_0-R` copies of `pi`. The rank defect, determinant
gain, and comparison cost are literally the same elementary divisors.

### BARRIER DIRECT-CARTIER

No square matrix which is integrally equivalent to the full-rank dilation
Vandermonde can simultaneously have Cartier rank at most `p^(nr)` modulo `p`
and retain a net Smith gain. A nonunit comparison pays the entire gain.

## 3. Effect on previous targets

The local results remain valid:

- Frobenius p-rank is exactly `p^(nr)`;
- Gorenstein--Cartier top-coefficient duality is primitive;
- a genuinely rank-deficient integral matrix has Smith valuation at least
  `N_0-R`;
- the divided-confluent dilation determinant is nonzero and primitive.

What fails is the inference that these four facts apply to one determinant
without further arithmetic cost. They concern different linearizations.

Therefore `CARTIER-COMPARISON` cannot ask for a unit comparison between the
two square matrices. Its generic complex realization must contain additional
analytic data whose small norm is not just a rebasing of the Vandermonde.

## 4. Viable replacements

Three mechanisms remain logically possible.

### Rectangular auxiliary complex

Use more algebraic sections than Cartier coordinates and construct a kernel
section by Siegel/slope methods. Its complex value is then estimated
analytically rather than identified with the full Vandermonde determinant.

### Derived torsion with an independent archimedean gain

Allow the comparison torsion of size `N_0-R`, but obtain a strictly larger
two-radius or multicenter archimedean saving. The torsion must appear
explicitly in the determinant-line metric.

### Arithmetic differential operator

Construct an integral Cartier or divided-Frobenius operator whose complex
realization is a genuinely different differential functional, with its own
nonvanishing theorem. It cannot be obtained from power rows by a hidden
unit change of basis.

## 5. TARGET RECTANGULAR-SLOPE

Let `S_D` be an integral lattice of algebraic sections and let `C_(p,n)` be
the Cartier-coordinate target of rank at most `R=p^(nr)`. Construct an
evaluation map

```text
ev_(p,n): S_D -> C_(p,n)
```

with `rank(S_D)>R`, and a nonzero kernel section `s`, such that:

1. the height of `s` from the arithmetic Siegel/slope lemma includes all
   comparison torsion;
2. the restriction of `s` to the exponential graph has a separate zero
   estimate preventing identically zero behavior;
3. multicenter analytic continuation makes its first nonzero jet strictly
   smaller than the complete height and capacity cost;
4. the resulting Philippon or slope criterion yields
   `trdeg>=m`.

This is no longer a lower bound for a preselected Vandermonde determinant.
It is an auxiliary-section construction driven by the Frobenius rank defect.
That distinction is forced by Theorem 1.1.
