# Witt and crystalline Frobenius only return the Tate factor

## Status

- `THEOREM` records the de Rham--Witt identities for Teichmuller logarithms.
- `NORMALIZATION AUDIT` separates Cartier/Witt Frobenius from unnormalized
  crystalline pullback.
- `BARRIER` shows that Verschiebung and Tate factors do not supply free
  finite-place smallness to the logarithmic auxiliary determinant.

## 1. The Witt lift preserves the logarithmic unit root

Let `[u]` be the Teichmuller lift of a unit.  In the de Rham--Witt complex,

```text
F([u])=[u]^p,
F(d[u])=[u]^(p-1)d[u].
```

Therefore

```text
F(dlog [u])
 =F(d[u]/[u])
 =[u]^(p-1)d[u]/[u]^p
 =dlog [u].                                      (1.1)
```

The mod-`p` Cartier identity in note 303 is thus not a first-level accident:
it persists through all Witt lengths.  Coefficients in an unramified
extension are merely moved around their Frobenius orbit.

## 2. Why crystalline Frobenius sometimes appears to give `p`

There are two standard normalizations.  The de Rham--Witt operator `F` on
degree-one forms is divided by the degree-one Tate factor.  The geometric
Frobenius pullback `Phi` on crystalline/de Rham degree one instead satisfies

```text
Phi(dlog u)=dlog(u^p)=p dlog u.
```

On degree `i`, the comparison is schematically

```text
Phi=p^i F.
```

Thus the apparent positive slope of `dlog u` for `Phi` is precisely its
Tate weight.  The Kummer/logarithm class naturally belongs with a Tate
twist, and after twisting by `(1)` equation (1.1) is again the relevant
unit-root statement.

Counting the `p` in `Phi(dlog u)` as extra determinant divisibility while
also retaining the untwisted height lattice would mix two normalizations.
In the elementary polynomial picture the same factor is already the degree
cost of the power map `u -> u^p`.

## 3. Verschiebung manufactures only lattice rescaling

The Witt operators satisfy

```text
F V=p,
F dV=d.
```

Hence inserting `V^j` can manufacture a factor `p^j` after applying
Frobenius.  But after inverting `p`,

```text
V^j=p^j F^(-j).                                  (3.1)
```

This is a rescaling of the chosen integral lattice, not a new zero or a new
congruence of the original logarithmic jet.  Any determinant gain `p^(jM)`
from `M` rows is accompanied by the same index in the comparison lattice.
At the ghost-coordinate level, `V^j` simply inserts `j` initial levels;
forgetting their lattice index would be the same denominator omission.

## 4. Syntomic cones do not automatically change the ledger

Syntomic constructions compare a filtered de Rham object with a Frobenius
object through operators of the form `1-Phi/p^r`.  For the logarithmic
Kummer class the natural weight is `r=1`, so the quotient `Phi/p` is the
unit operator seen in (1.1).  The resulting regulator can encode a genuine
extension class and a `p`-adic logarithm, but it does not by itself give a
growing positive valuation of the complex logarithmic branch.

Moreover, the selected small quantity in the curve specialization is

```text
Lambda_i(P)=a_i log R_1(P)-a_1 log R_i(P)
```

for one chosen complex sheet.  A syntomic regulator at `mathfrak p` uses a
separately chosen `p`-adic logarithm.  A comparison theorem at one place
does not identify these two analytic branch constants.  This is the same
cross-place matching obstruction already visible in notes 298 and 300.

## 5. Sharpened target

Moving from Cartier to de Rham--Witt, crystalline, or elementary syntomic
cohomology therefore does not evade the factorial deficit:

```text
Witt F on dlog            -> eigenvalue 1;
crystalline Phi on dlog   -> p = Tate-weight factor;
Verschiebung              -> p times inverse F, with equal lattice index;
syntomic Phi/p on Kummer  -> again unit-root.
```

A useful positive-slope object must consequently satisfy all three
conditions:

1. its slope survives the natural Tate normalization;
2. its integral lattice supplies growing divisibility not equal to a
   comparison-lattice index;
3. its regulator is forced to match the selected complex logarithmic
   branch at enough conjugate places.

No standard `dlog` or Kummer realization has these properties.  If a
cohomological route exists, it must use a genuinely higher extension or a
global motivic relation rather than the ordinary first logarithm class.

## Sources

- Hesselholt--Madsen, *The de Rham--Witt complex in mixed characteristic*:
  the Witt-complex identities and the logarithmic Frobenius formula.
- Hesselholt--Madsen, *The de Rham--Witt complex and p-adic vanishing
  cycles*: `F dlog=lambda(dlog)` in the logarithmic Witt complex.
- Note 303 for the Cartier/Moore calculation.
