# 728. Finite Fontaine truncation is enough for the terminal polynomial

Notes 355, 361, and 727 leave a cross-realization zero-transfer problem.
For a cleared full-circuit tensor relation of total degree `D`, this problem
does not require the full infinite Fontaine period ring.  A finite quotient
through order `D` is enough.  This `D` must be distinguished from the degree
`d` in the terminal logarithm variable used by the later root count.

## 1. Finite filtration lemma

Let `R` be a de Rham representation of `G_K`.  Suppose the dual de Rham
filtration satisfies

```text
Fil^0 D_dR(R*) = D_dR(R*),
Fil^(h+1) D_dR(R*) = 0.
```

For `v in R` and `eta in D_dR(R*)`, let `<v,eta>` be their comparison period
in `B_dR^+`.  Then

```text
<v,eta> = 0
    iff
<v,eta> = 0 mod t^(h+1).                               (1.1)
```

### Proof

Let `W` be the `Q_p`-span of the Galois orbit of `v`.  It is a de Rham
subrepresentation.  If `<v,eta>` lies in `t^(h+1)B_dR^+`, equivariance gives
the same containment for every Galois translate, so the restriction
`eta_W` lies in `Fil^(h+1)D_dR(W*)`.  Strict exactness of the filtered de
Rham functor identifies this with the quotient filtration induced from
`D_dR(R*)`; it is zero by hypothesis.  Hence `eta_W=0`, and evaluation at
`v` is zero.  The converse is immediate.

This is the finite filtration argument isolated as Lemma 3.6 in Mohajer's
2026 preprint; the proof uses only standard strict exactness of `D_dR`.

## 2. Polynomial degree becomes tensor filtration

Let `x_1,...,x_m` be entries of a comparison matrix for a representation
whose dual filtration is concentrated in degrees zero and one.  A monomial
of total degree `r` is a comparison period of the `r`-fold tensor power.
Its dual filtration is concentrated in degrees `0,...,r`.

Therefore any polynomial `P` of total degree at most `D` is one comparison
pairing on a finite direct sum

```text
1 + R + R^tensor2 + ... + R^tensor D.
```

Applying (1.1) with `h=D` gives

```text
P(full B_dR periods)=0
    iff
P(periods mod t^(D+1))=0.                              (2.1)
```

The order `D+1` is sharp in general: a nonzero filtration-one period raised
to the `D`th power vanishes modulo `t^D` but not modulo `t^(D+1)`.

## 3. Application to the terminal Kummer relation

The terminal circuit supplies a polynomial `P` of degree `d` in its Kummer
period coordinate, with coefficients in the lower circuit field.  Clear the
denominators of those coefficients and express the result in all circuit
period coordinates.  Let `D` be its total tensor degree.  In general `D>=d`.
Once the whole circuit is realized by one tensor-compatible de Rham object,
it is enough to prove the finite statement

```text
P(c_infinity)=0
    =>
P(u_q)=0 in B_dR^+/t^(D+1).                            (FZTR_D)
```

Equation (2.1) lifts `FZTR_D` to `P(u_q)=0` in full `B_dR`.  Fontaine's
Kummer formula then propagates the zero along

```text
u_q -> u_q+k t,
```

and the Lean-checked root count gives the contradiction.

It is important to lift to full `B_dR` **before** root counting.  The
truncated quotient has nilpotents, so the usual distinct-roots theorem does
not apply directly there.

## 4. Revised closure chain

```text
complex terminal zero
        |
        | FZTR_D                                  [OPEN]
        v
zero in B_dR^+/t^(D+1)
        |
        | finite filtration lemma                 [THEOREM]
        v
zero in full B_dR
        |
        | Kummer Galois translations              [THEOREM]
        v
d+1 distinct full-field zeros
        |
        | root count                              [LEAN CHECKED]
        v
contradiction
```

This identifies `FZTR_D` with the finite arithmetic-jet realization target
of Notes 616 and 676: the required jet depth is not unspecified; it is the
total tensor degree of the cleared full-circuit relation.  The later number
of Kummer branches remains only `d+1`.

## 5. Remaining construction issue

The finite filtration lemma is internal to one p-adic realization.  It does
not create `FZTR_D`.  A valid construction must still:

1. represent every monomial of `P` in tensor powers of one common circuit
   object;
2. give both complex and truncated `B_dR` evaluation maps from that common
   finite tensor span;
3. prove that the selected complex kernel element maps to zero modulo
   `t^(D+1)`; and
4. keep the lower-field coefficients fixed under the Kummer subgroup.

Items 1, 2, and 4 are structural.  Item 3 is the sole cross-realization
arithmetic assertion left by this reduction.

## Primary sources

- Mohammadreza Mohajer, *Rational Elliptic Period Relations Across
  Realizations*, Lemma 3.6 and Corollary 3.8:
  https://arxiv.org/abs/2611.25399
- Mohajer--Sebbar, the degree-one `B_dR^+/t^2` comparison for 1-motives:
  https://arxiv.org/abs/2507.15020

## Status

- `THEOREM`: degree-at-most-`D` polynomial relations in filtration-one
  comparison entries are detected modulo `t^(D+1)`.
- `REDUCTION`: finite zero transfer `FZTR_D` implies full `ZTR`, then KGC,
  then the terminal contradiction.
- `BARRIER`: filtered injectivity is place-internal and does not itself map
  a complex zero to a truncated p-adic zero.
- `TARGET`: construct `FZTR_D` for the full defect-one circuit.
