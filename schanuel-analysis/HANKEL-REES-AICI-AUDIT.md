# Hankel multi-Rees audit for filtered strictness

## 1. Located theorems

Le Dinh Nam, *The determinantal ideals of extended Hankel matrices*
(arXiv:1008.3843), proves for the relevant family of extended-Hankel
determinantal ideals that:

- products have linear resolutions;
- the multi-homogeneous Rees algebra is normal and Cohen--Macaulay;
- the multi-Rees defining ideal has a quadratic Groebner basis.

Sepehr Jafari, *Linear resolutions and Groebner basis of Hankel
determinantal ideals* (arXiv:1810.02139), proves for a family of close Hankel
cuts that:

- taking initial ideals commutes with products;
- the multi-Rees algebra is Koszul, normal, and Cohen--Macaulay;
- its natural generators form a Sagbi basis.

These are the right kinds of statements for `AICI`: normality identifies
integral closure through Rees valuations, while the Sagbi degeneration makes
those valuations combinatorial and compatible with adjacent cuts.

## 2. Match with the orbit matrix

After ordering the curve-coordinate coefficients by degree, multiplication
by `{1,V}` is a first-prolongation/Toeplitz operation. Consecutive derivative
and orbit columns form a confluent Krylov block. The top additive layer is
converted to spectral coefficients by the Euler--Vandermonde matrix. Thus,
after inverting the structural determinant, the associated graded matrix has
the same staircase shape as adjacent cuts of an extended Hankel matrix.

This explains the exact zero-defect scans and suggests the following proof:

1. identify the associated-graded orbit matrix with a specialization of the
   extended-Hankel multi-Rees presentation;
2. use the quadratic straightening relations to prove strictness of the two
   adjacent Fitting ideals;
3. lift through the Euler--Vandermonde and curve-basis transformations;
4. charge primes where those transformations are nonunits to the structural
   factorial/discriminant budget.

## 3. Remaining mismatch

The cited theorems concern generic Hankel variables and specified close cuts.
Our entries are linear forms in the coefficients of one polynomial, then
specialized by orbit nodes and reduced by a fixed curve equation. Normality,
Sagbi bases, and product-compatible initial ideals do not automatically
survive such a linear specialization.

Therefore the literature does not yet prove filtered strictness. The next
exact algebraic check is to write the associated-graded orbit matrix as an
explicit Hankel specialization and verify that the quadratic straightening
relations remain a Groebner basis, or at least that they imply

```text
overline(I_R(M))=overline(m I_(R-1)(B)).
```

## 4. Sources

- https://arxiv.org/abs/1008.3843
- https://arxiv.org/abs/1810.02139

## 5. Laplace reduction and exact base case

Laplace expansion along the constant row gives the unconditional containment

```text
I_R(M) subset m I_(R-1)(B).
```

Thus only the reverse integral-closure containment is open. Moreover, the
exact `A=1` calculation gives equality of these ideals: both degree-four
generator spaces have dimension 22 and their joint span also has dimension
22. See `ADJACENT-LAPLACE-REVERSAL-TARGET.md` and
`computations/adjacent_ideal_span_scan.py`.

This sharpens the specialization warning. Jafari's close-cut theorem does
not cover arbitrary cuts, and the paper records failure of product-compatible
initial ideals outside the close family. Any Hankel argument here must first
identify the orbit matrix with the allowed family, or prove the reverse
Laplace containment directly from the orbit relations.

## 6. Exact divided-power identification and final applicability check

The falling-Stirling analysis makes the Hankel match exact. With
`P_i=i!p_i` and output basis `Z^h/h!`, ordinary differentiation has matrix

```text
[P_(h+k)]_(h,k),
```

and the second spectral colour is obtained by the integral Pascal/Jordan
right action. Thus factorial normalization is the only obstruction to an
actual Hankel jet kernel.

This does **not** place the required induction inside Jafari's theorem. His
family consists precisely of the four cuts

```text
(1,N), (1,N-1), (2,N), (2,N-1).
```

Our additive tails require cuts at every level. Remark 2.17 of that paper
states that for `N>=6`

```text
in(I_(1,N),2 I_(3,N),2)
 != in(I_(1,N),2) in(I_(3,N),2),
```

so product-compatible SAGBI degeneration already fails for a gap of two.
Nam's theorem controls products of size ideals inside one extended-Hankel
family, but it does not assert flatness after the three curve-composition
maps and the two-colour linear specialization used here.

Therefore the Hankel papers validate the factorial-path straightening
template but cannot be cited as the missing strictness theorem. The exact
remaining object is recorded in
`MIXED-FALLING-STIRLING-MAPPING-CONE.md`.
