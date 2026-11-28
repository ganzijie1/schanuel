# Why one Plucker representation cannot encode the flag polymatroid

The degree-`2A+2` monomials of `K_A` form a proper discrete polymatroid: some
coordinate widths exceed one, so it is not a translate of a matroid.

Baker, Huh, Kim, Kummer, and Lorscheid prove an idempotency principle for
polymatroid representations: a proper polymatroid has no representation over
an ordinary field in their Plucker sense; such a representation requires an
idempotent tract (in particular `-1=1`). See *Representation theory for
polymatroids*, arXiv:2507.14718, Section 4.3:

https://arxiv.org/abs/2507.14718

This does not obstruct our determinant span. Our construction uses a linear
span of many ordinary Plucker charts, not one Plucker point whose nonzero
coordinates have exactly the flag support. It does rule out a tempting proof
shortcut: the flag monomials cannot be declared the bases of one
field-representable polymatroid and handled by the ordinary Grassmannian
theory.

Together with the explicit `A=2` chart artifacts, the theorem supports the
Fitting-ideal formulation: several charts must collectively cover the
transversal product `T_0^2...T_A^2`.
