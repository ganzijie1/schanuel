# Power-map centres are suboptimal on the toric cylinder

## Status

- `THEOREM`: computes the natural Hilbert cost and Schwarz gain for the
  one-parameter centre set `alpha,2alpha,...,N alpha` on the cylinder.
- `BARRIER`: after the degree growth of `[k]Y` is retained, the optimized
  multicentre gain is no larger than the one-centre gain and is strictly
  worse when `dim Y>0`.

## 1. Algebraic realization of the centres

Let

```text
Y subset G_m^m,       d=dim Y=m-2,
y=exp(alpha a) in Y.
```

For every positive integer `k`,

```text
exp(k alpha a)=y^k in [k]Y,                               (1.1)
```

where `[k]` is the torus power map.  Thus the scalar centres `k alpha`
have honest algebraic supports, unlike arbitrary points chosen from the
Gauss image.

Let `B_V` be the Laurent box of dimension `asymp V^m`.  Impose radial
vanishing of order `T` on each `[k]Y`, `1<=k<=N`.

## 2. Degree growth and condition count

In a fixed toric compactification, pulling a degree-`V` section back under
`[k]` gives degree `O(kV)`.  Hence the Hilbert function on the
`d`-dimensional variety `Y` gives

```text
rank conditions at centre k <=C_Y T(kV)^d.                (2.1)
```

Using the targets as a direct sum and summing powers,

```text
codim kernel
 <=C_Y T V^d sum_(k<=N)k^d
 <=C'_Y T V^d N^(d+1).                                  (2.2)
```

Therefore the standard abundant-kernel region is

```text
T N^(d+1)=o(V^2).                                        (2.3)
```

The estimate is optimistic for the construction: additional heights and
endomorphism degrees can only add cost.  Dependencies among exceptional
coincident images would require separate dynamical structure; finite
stabilizer excludes the ordinary invariant-factor explanation.

## 3. Exact multicentre disk scale

For a resulting auxiliary polynomial put

```text
f(z)=P(exp(a z)).                                         (3.1)
```

It has zeros of order at least `T` at

```text
alpha,2alpha,...,N alpha.                                 (3.2)
```

On a disk of radius `R` containing these centres, the zero product gives

```text
T sum_(k<=N) log(R/(C k))
=NT log(R/N)+O(NT).                                      (3.3)
```

The exponential growth is `O(VR)`.  Optimization gives

```text
R asymp NT/V,
gain G(N,T,V)=NT log(T/V)+O(NT),                          (3.4)
```

provided `T/V` tends to infinity.  Notice that increasing the number of
centres does not replace the required local ratio `T/V`: the disk must
also grow far enough to contain the last centre.

## 4. Optimization

Take the largest abundant order, up to a slowly growing margin `omega`:

```text
T=V^2/(N^(d+1)omega).                                    (4.1)
```

Then

```text
T/V=V/(N^(d+1)omega),                                    (4.2)
```

and the leading gain is

```text
G_N
asymp [V^2/(N^d omega)]
      log[V/(N^(d+1)omega)].                             (4.3)
```

### THEOREM 4.1 -- ONE CENTRE IS PARAMETER-OPTIMAL

Throughout the supercritical range in which the logarithm in (4.3) is
positive, its right side is decreasing in `N` for every `d>=0`.  For the
remaining positive-dimensional cylinder (`d=m-2>=1`) the loss already has
the power factor `N^(-d)`.

Hence the natural power-map multicentre construction has maximal
asymptotic Schwarz gain at `N=1`.

### Proof

Both `N^(-d)` and

```text
log[V/(N^(d+1)omega)]
```

are nonincreasing in `N`; the logarithm is positive in the stated range.
For `d>0` the first factor is strictly decreasing, and for `d=0` the
logarithm is strictly decreasing. `square`

## 5. Relation to earlier multicentre estimates

Note 272 considered the full coordinatewise `S^m` grid and found a strict
interpolation/multiplicity exponent gap.  The present calculation tests the
smaller and more natural scalar family `[k]Y`.  It avoids the `S^m` count,
but the degree growth `k^d` of the moving supports exactly removes the
apparent benefit.

Earlier radial multicentre ledgers with a larger additive--toric source can
show a conditional average-height margin.  On the final pure toric cylinder,
after quotienting to the actual minimal envelope, equations (2.2)--(4.3)
show that adding power centres does not improve the decisive analytic
scale.  The pointed/normalization problem is therefore not repaired by
this family.

## 6. Consequence

Among algebraically available centres on the scalar exponential curve,
the one-centre order `T asymp V^2/omega` is already optimal for the
Hilbert-versus-Schwarz ledger.  A useful multicentre construction would
have to avoid the `k^d` degree cost, for example through bounded-degree
translations; the rational independence of `a` provides no nontrivial
torsion translations of the same exponential trajectory.
