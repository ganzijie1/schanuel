# T4 Doran--Kerr toric K-theory transfer audit

## 0. Verdict

Doran--Kerr's toric hypersurface construction validates an important
methodological link:

```text
tempered coordinate symbol -> completed motivic class
                            -> constant-term regulator period.
```

It does not directly supply the missing second class for the present
six-term family.  Their principal construction starts from an anticanonical
pencil associated with a reflexive polytope and completes the single
coordinate symbol.  Our simplex has

```text
h*=(1,2,2,2)
```

and two strict interior lattice points.  Its `h*` polynomial is not
palindromic, so the simplex is not reflexive (up to lattice translation).
The current two-interior-parameter surface is therefore outside that direct
Calabi--Yau pencil theorem.

```text
DORAN_KERR_METHOD_RELEVANT: YES
DIRECT_REFLEXIVE_PENCIL_APPLICATION: NO
NUMBER_OF_CLASSES_PRODUCED_BY_COORDINATE_COMPLETION: 1
SECOND_OWNER_SUPPLIED: NO
SCHANUEL_PROVED: FALSE
```

## 1. What the theorem actually constructs

The construction begins with

```text
xi={x_1,...,x_n}
```

on the open torus hypersurface.  Temperedness is defined by triviality of
the induced coordinate symbols on every toric stratum.  Under the stated
regularity/combinatorial hypotheses, this one symbol completes to a higher
Chow/motivic class.  Its fundamental regulator period is expressed through
the constant terms of powers of the Laurent polynomial.

This strongly supports the interpretation of our constant-term Hessian as
the variation of one coordinate-symbol regulator, provided its completion
and normalization are proved.  It does not turn the two derivatives of that
period into two motivic classes.

## 2. Why the main theorem does not transfer literally

A lattice polytope admitting a reflexive translation has one interior
lattice point, and its Ehrhart `h*` polynomial is palindromic.  The audited
simplex has two interior points and `h*=(1,2,2,2)`, whose reverse is
`(2,2,2,1)`.  Both invariants rule out reflexivity.

The two variable coefficients also describe a two-parameter deformation,
not the one-parameter anticanonical pencil used for the fundamental period
formula.  One may still imitate the Gersten/localization construction on
our toric compactification, but every boundary correction and independence
claim must then be proved directly.

## 3. Consequence for the second-owner search

The primary paper does not assert that two interior coefficient directions
produce two completed cycles.  Its cycle is the coordinate symbol already
present in our ledger.  Combining this with the elementary-symbol no-go
leaves only a genuinely new cycle construction, such as a nondecomposable
higher-Chow cycle or relative GKZ/polylogarithmic class.  Such a class must
come with a Gersten boundary cancellation and regulator pairing; it cannot
be inferred from the two-dimensional `H^(2,0)` bundle.

Primary reference:

- Doran--Kerr, *Algebraic K-theory of toric hypersurfaces*,
  <https://arxiv.org/abs/0809.4669>.

Run:

```text
python computations/check_t4_doran_kerr_toric_ktheory_transfer.py
```

