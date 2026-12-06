# The explicit minimal `4,2` columns span the preterminal relation space in small degrees

> **Correction beyond the tested range.**  The odd-coupling-only column
> selection below works through `L=3` because no even coupling propagation
> is active before terminal saturation.  It fails first at `L=4,T=44`:
> its `276` columns have rank `260`.  Adding the `16` active `h=4` even
> coupling columns gives `292` columns of rank `276`.  Thus even tails add
> no new *minimal associated-graded generator*, but their coupling equations
> cannot simply be deleted from an actual chain presentation.  The valid
> general object is the full coupling complex with syzygies, not the
> odd-only free module.

## 1. Candidate minimal family

At radial cutoff `T`, retain exactly the following lower/upper columns from
Note 1002:

1. the layerwise columns at `h=0,1`;
2. one layerwise column on each chart for every `h>=2`;
3. one coupled column on each chart for odd `h>=3` only.

For a column whose operator is `P^h`, retain its shift `q` precisely when

```text
q+hB<T,
```

with `h` replaced by `1` at layers zero and one.  The number of columns is

```text
4 max(T-B,0)
+2 sum_(h>=2) max(T-hB,0)
+2 sum_(h>=3, h odd) max(T-hB,0).                 (1.1)
```

Through `L=3` this realizes the integrated minimal generator count

```text
4x+2x^2/(1-x)+2x^3/(1-x^2).
```

Even coupling identities are omitted in this small-degree test.  The
`L=4` correction above shows that being a boundary inside the two-periodic
odd-tail complex still makes the even equation necessary as part of the
chain presentation.  Treating every coupling as free overcounts, but
deleting all even couplings undercounts; the missing datum is the
differential between them.

## 2. Exact comparison with the complete left kernel

The checker

```text
python tools/check-minimal-42-chart-generators.py
```

does four independent computations over `F_1000003`:

1. builds the complete centered Stirling--Hermite coefficient matrix;
2. builds the explicit columns of Section 1 from the closed rational
   formulas, then reduces them modulo the prime;
3. verifies that their product with the source matrix is zero;
4. compares their rank with the full left-nullity of the source matrix.

The representative output is

```text
L=1, T=5:   nullity=8,   candidates=8,   excess=0
L=1, T=6:   nullity=12,  candidates=12,  excess=0

L=2, T=10:  nullity=20,  candidates=20,  excess=0
L=2, T=14:  nullity=44,  candidates=44,  excess=0
L=2, T=15:  nullity=60,  candidates=50,  excess=10

L=3, T=14:  nullity=28,  candidates=28,  excess=0
L=3, T=27:  nullity=130, candidates=130, excess=0
L=3, T=28:  nullity=168, candidates=140, excess=28.
```

Additional direct runs at every `10<=T<15` for `L=2` and every
`14<=T<28` for `L=3` give equality at every preterminal cutoff.

Thus, in these degrees, the explicit minimal family is not merely a set of
valid relations: it is a basis of the entire relation space before source
saturation.

## 3. The terminal excess is a different object

Put

```text
M=(L+1)B.
```

At `T=M`, the source has only `M^2` columns.  For `L=2,3`, the complete
left kernel becomes larger than the unsaturated boundary module by `10`
and `28`, respectively.  These additional vectors appear exactly when the
row rank hits the finite source dimension.  They are therefore terminal
source-saturation relations, not missing chart or cone-vertex generators.

This separation is essential for the pointed problem:

```text
preterminal left kernel = boundary resolution,
terminal excess         = finite-source/Macaulay quotient.
```

Adding the terminal excess to `K_chart` would erase the class whose anchor
or pointed cofactor must instead be shown nonzero.

## 4. General characteristic-zero implication of Note 94

If Theorem 2.1 and Theorem 4.1 of Note 94 are accepted with their stated
filtered chain equivalence, then the **rank formula** is general before
saturation.  It does not imply that the odd-only columns form a general
basis.  What follows generally is instead:

- Note 1002 realizes the layerwise and all coupling symbols by actual row
  relations;
- the even/odd Veronese resolution of Note 63 proves that their associated-
  graded classes have precisely the minimal series in Section 1;
- the filtered equivalence of Note 94 predicts the homology after the
  internal coupling syzygies are imposed;
- its rank formula gives the complete pre-saturation nullity, but an
  explicit differential or pivot selection is still needed to extract a
  basis from the redundant all-layer columns.

The small-degree checker independently verifies the odd-only conclusion
only through `L=3` and records its first failure at `L=4`;
it does not verify the full general filtered equivalence.  In particular,
it does not supply the integral transition matrices or their adelic height.

## 5. Remaining chain-level work

The row-space part of the chart map now has a canonical candidate basis.
The remaining homological data are:

1. explicit syzygies expressing the omitted even couplings as boundaries
   and relating successive odd-tail columns;
2. the grid-intersection and parity-Koszul differentials at degree `2B` and
   above, with fixed Appell and Cech signs;
3. a literal identification of this generator complex with the integral
   A3/Koszul SDR, followed by the native-shifted `d kappa=kappa d` check;
4. a separate terminal complex retaining, rather than quotienting out, the
   finite-source excess needed for the pointed Macaulay class.

This locates the next obstruction more sharply: the candidate image of
`kappa_L` is now explicit and has the correct tested rank; its source
differential and terminal attachment remain to be constructed.
