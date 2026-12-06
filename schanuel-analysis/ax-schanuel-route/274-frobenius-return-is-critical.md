# Frobenius return is critical, not supercritical

## 1. Exact local return

Let `K` be a number field, let `v` be a good nonarchimedean place above an
odd rational prime `p`, and let `y` be a `v`-adic unit.  Write `h` for the
order of the residue of `y` in the finite residue field.  Then

```text
y^h in 1+m_v.
```

For `r>=0`, the local lifting-the-exponent identity gives, outside the
standard finite exceptional set,

```text
v(y^(h p^r)-1)=v(y^h-1)+r v(p).                           (1.1)
```

Consequently, for

```text
k_r=1+h p^r,
```

the torus points `[k_r]y` and `y` satisfy

```text
v(y^k_r-y)=v(y^h-1)+r v(p).                               (1.2)
```

Thus Frobenius/power return supplies a genuine second-center `p`-adic
smallness.

## 2. Comparison with complexity

However,

```text
log k_r=r log p+O(1),                                     (2.1)
```

so the negative local logarithm in (1.2) is only linear in `log k_r`.
The projective degree of the coordinatewise torus map `[k_r]` is a positive
power of `k_r`; its logarithmic degree and coefficient-height costs are
also linear in `log k_r`.  Hence the return exponent is critical:

```text
-log |[k_r]y-y|_v = O(log deg [k_r]).                      (2.2)
```

There is no analogue here of a Diophantine approximation exponent strictly
larger than its denominator exponent.

Using several primes does not improve the exponent.  If `k` is chosen to
contain prime powers `p^(r_p)` required by simultaneous returns, then

```text
sum_p r_p log p <= log k,                                 (2.3)
```

up to the residue-order factors.  The total finite-place gain is again at
most the logarithmic complexity of the power map.

## 3. Determinants

For a collision determinant with `M` rows, congruence of two centers to
order `p^r` can contribute at most `O(M r log p)` before higher collision
multiplicities are counted.  The same power map changes monomial degrees
and the integral comparison lattice by `O(M log k_r)`.  Equation (2.1)
shows that these are the same scale.  Tensoring rows or taking Cartesian
products multiplies both sides and creates no strict surplus.

## 4. Consequences for geometric imports

* A plain Frobenius lift gives congruence modulo `p` while its degree is a
  positive power of `p`; this is again critical.
* Hecke or modular correspondences can have spectral square-root
  cancellation, but a general codimension-two torus variety `Y` carries no
  canonical Hecke action or automorphic local system.  Such cancellation
  cannot be imported without first proving extra motivic/modular structure
  of `Y`.
* Symplectic or spectral geometry may organize a correspondence once such
  structure exists, but it does not manufacture the missing arithmetic
  action on an arbitrary `Y`.

Therefore finite-place recurrence is a legitimate second-smallness source,
but the elementary toric Frobenius return has exactly critical strength.
A successful use needs an additional defect-dependent saving, a
supercongruence, or a correspondence whose degree grows more slowly than
its local intersection multiplicity.

This complements note 27: note 27 shows that lifting a Frobenius *syzygy*
term by term is much worse than critical (`p log 2` height versus `log p`
divisibility), whereas the present note shows that working directly with
near-returning torus points improves the ledger only to equality, not to a
strict surplus.
