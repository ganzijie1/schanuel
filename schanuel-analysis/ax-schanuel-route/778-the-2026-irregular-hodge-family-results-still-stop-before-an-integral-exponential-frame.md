# 778. The 2026 irregular-Hodge family results still stop before an integral exponential frame

The target left by Notes 776--777 is an integral exponential normal-function
column that is simultaneously visible in the selected complex
rapid-decay/de Rham realization and in finite-place Kummer or theta Fitting
lattices.  This note audits the 2026 irregular-Hodge results against that
target.

## 1. New family-level theorems

Haoxu Wang, arXiv:2609.26239, proves for smooth Deligne--Mumford
Landau--Ginzburg families with fixed pole orders that:

1. exponentially twisted de Rham cohomology forms an algebraic vector
   bundle with an integrable connection;
2. every rational irregular-Hodge level is a subbundle with locally free
   quotient;
3. the construction commutes with arbitrary finite-type base change; and
4. the connection satisfies shifted Griffiths transversality.

The companion paper arXiv:2608.08539 proves `E_1` degeneration at every
rational irregular-Hodge index for suitable Deligne--Mumford stacks, using
finite flat descent for Kontsevich complexes.  Qin--Zhang,
arXiv:2603.06040, characterize irregular Hodge numbers through classical
Hodge-theoretic data and prove deformation-independence in nondegenerate
families.

These results improve the complex family side of Notes 279, 488, and 522.
In particular, once a circuit exponential twist is realized as a
Landau--Ginzburg family of fixed pole type, its filtered de Rham carrier can
be varied algebraically with the cofactor parameter and pulled back through
finite-type circuit charts without losing local freeness.

## 2. Exact typing against the Schanuel target

The required object in Note 776 has four layers:

```text
(A) algebraic family with connection and filtration,
(B) selected rapid-decay/Betti frame carrying exp(-x),
(C) integral p-adic/crystalline or syntomic lattice at every good prime,
(D) one comparison morphism preserving the framed coefficient and the
    primitive theta/Kummer Yoneda line.                         (2.1)
```

The 2026 theorems strengthen (A).  They are formulated over `C` and prove
neither (C) nor (D).  `E_1` degeneration and local freeness do not choose the
selected rapid-decay path in (B).  Base-change compatibility is finite-type
algebraic base change on the complex family; it is not a Betti--crystalline
or rapid-decay--syntomic comparison.

Likewise, equality or constancy of irregular Hodge numbers controls ranks of
graded bundles, not elementary divisors of an integral lattice.  It cannot
supply the positive finite Fitting slope required in Note 501.

## 3. Consequence for the current route

The new family theorem can legitimately be used for the following rational
step:

```text
cofactor chart -> algebraic filtered irregular-de-Rham bundle
               -> complete Hasse/Gauss--Manin jet packet.       (3.1)
```

It cannot justify the next arrow

```text
filtered irregular-de-Rham packet
 -> common integral theta/exponential linking lattice.          (3.2)
```

Thus the no-go boundary in Notes 492, 510, 515, 518, and 522 survives the
2026 literature search.  A proof using these papers must still construct a
new framed integral comparison or replace the product formula by a
different quantitative lower bound.

## Status

- `IMPORTED`: algebraic variation, arbitrary finite-type base change,
  shifted Griffiths transversality, and locally free irregular-Hodge levels.
- `NOT PROVIDED`: selected rapid-decay frame, crystalline/syntomic integral
  lattice for that frame, or a theta-to-circuit coefficient correspondence.
- `CONSEQUENCE`: the complex multilevel Hasse carrier is better founded,
  but the same-line integral linking class remains open.

## References

- H. Wang, *Irregular Hodge Bundles for Deligne--Mumford Landau--Ginzburg
  Families with Fixed Pole Orders*, arXiv:2609.26239,
  https://arxiv.org/abs/2609.26239.
- H. Wang, *E1-Degeneration for Irregular Hodge Filtrations on
  Deligne--Mumford Stacks*, arXiv:2608.08539,
  https://arxiv.org/abs/2608.08539.
- Y. Qin and D. Zhang, *Classical and irregular Hodge numbers*,
  arXiv:2603.06040, https://arxiv.org/abs/2603.06040.

