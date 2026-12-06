# The minimal support has a generic normal bundle

## 1. The counterexample point is generic and smooth

Let

```text
p=(c,exp(c)),
W=Zcl_Qbar(p) subset G_a^m x G_m^m              (1.1)
```

for a minimal counterexample.  Then `W` is irreducible and

```text
dim W=m-1.                                      (1.2)
```

By definition, evaluation at `p` embeds the function field `Qbar(W)` into
`C`; equivalently, `p` is a `Qbar`-generic point of `W`.

### THEOREM 1.1 -- GENERIC REGULAR EMBEDDING

The point `p` belongs to the smooth locus `W_sm`.  On a nonempty
`Qbar`-open neighbourhood `U subset W_sm`, the embedding

```text
U -> G_a^m x G_m^m                              (1.3)
```

is regular of codimension `m+1`.  Its normal cone is the vector bundle

```text
C_U G = N_(U/G)=Spec_U Sym(I/I^2),              (1.4)
```

of rank `m+1`.

### Proof

An irreducible reduced variety over a characteristic-zero field has a
nonempty smooth open locus defined over that field.  If `p` lay in its
proper closed complement, every equation of that complement would vanish
at the generic point and the complement would equal `W`, a contradiction.
Thus `p in W_sm`.

Both `U` and the ambient algebraic group are smooth.  A closed immersion
between smooth varieties is a regular immersion; its conormal sheaf
`I/I^2` is locally free of rank

```text
2m-(m-1)=m+1.
```

For a regular immersion the associated graded algebra is
`Sym(I/I^2)`, proving (1.4).

## 2. Consequences for the Rees model

Over `U`, the ordinary Rees degeneration of the support is therefore not
an arbitrary Cohen--Macaulay cone: it is a polynomial algebra in `m+1`
normal variables over `O_U`.  Its normal-direction truncations have the
standard Koszul resolutions and their only irrelevant-ideal homology is
supported on the zero section or the projective boundary.

This does not assert that every filtered radial comparison map is already
the ordinary normal-cone Koszul map.  It shows that any additional generic
homology must come from failure of that comparison, rather than from an
intrinsic singularity of the normal cone.

## 3. Singular-boundary terms are lower dimensional

Let

```text
S=W-W_sm.
```

Since `W` is irreducible of dimension `m-1`,

```text
dim S<=m-2.                                     (3.1)
```

For any fixed coherent sheaf on a projective compactification, the filtered
section ranks satisfy

```text
h_W(d)=O(d^(m-1)),
h_S(d)=O(d^(m-2)).                              (3.2)
```

Each radial jet component takes values in a quotient sheaf on `W`, and its
restriction to `S` has the second bound in (3.2).  Therefore the direct sum
of the `N T` **target components supported on `S`** has the rank bound

```text
main smooth contribution:
  O(N T (NL+T)^(m-1)),

singular-boundary contribution:
  O(N T (NL+T)^(m-2)).                          (3.3)
```

The ratio of this target-component bound to the corresponding smooth
target bound tends to zero in the parameter regimes of notes 43 and 51.
This statement concerns the ranks of the displayed jet targets; it does not
assert uniform Castelnuovo--Mumford regularity for the varying differential-
power ideals.  Such uniform regularity would be stronger and is not used.

## 4. Refined all-arity target

The general statement in note 71 allowed the special fibre to be an
arbitrary non-Cohen--Macaulay cone.  Theorem 1.1 shows that this is
unnecessarily broad for the leading asymptotic problem.

### TARGET GENERIC-KOSZUL RADIAL COMPARISON

On the smooth generic support `U`, construct a filtered comparison from the
radial jet restriction complex to the Koszul complex of the normal bundle
`N_(U/G)` such that:

1. the comparison is an isomorphism away from the zero section;
2. positive normal-degree homology is absent;
3. the terminal canonical-module pairing carries the anchor functional to
   a nonzero zero-section class;
4. extension across `S` changes the rank and height ledgers only by the
   lower-order terms (3.3).

If item 3 fails, items 1--2 force the remaining class to be supported on
the zero section.  Note 157 then turns its radial saturation into an
`R`-stable variety of dimension at most `m`, which differential
Ax--Schanuel excludes.

## 5. Relation to the rank-two model

In the log-product calculation the A3/four-state complex is a ramified
coordinate presentation of this pattern: local boundary homology is
removed, the rectangle Koszul pairing is perfect, and the only possible
remainder is the vertex class.  Notes 151--156 further identify its
spectral comparison with an endpoint Jacobi determinant.

The all-arity problem is therefore to prove that the same support statement
is functorial for the generic normal bundle.  It is no longer necessary to
classify arbitrary singular cones at the leading Hilbert scale.

### Later generic resolution

Note 223 constructs the normal component of the radial field, proves it is
nonzero at the generic point by differential Ax--Schanuel, and gives an
explicit filtered Spencer contraction.  This closes clauses 1--2 above.
The pointed global support/saturation clause remains.

## 6. Scope

The generic regular-embedding and lower-dimensional estimates are proved
above.  `GENERIC-KOSZUL RADIAL COMPARISON`, especially compatibility with
the actual radial derivation and the terminal anchor, remains unproved.
