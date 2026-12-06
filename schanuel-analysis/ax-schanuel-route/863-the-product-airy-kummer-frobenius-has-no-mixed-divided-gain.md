# The product Airy--Kummer Frobenius has no mixed divided gain

## Status

- **THEOREM:** after the natural Hasse/PD and Kummer normalizations, every
  first mixed coefficient of the product Frobenius lift is a unit.
- **NO-GO:** tensoring the marked Airy Frobenius with the universal Kummer
  residual does not create the nonunit `d_2` requested in Note 859.
- **CONSEQUENCE:** the missing class must be a nonsplit relative coupling;
  it cannot be generated functorially from the two separate coordinate
  Frobenii.

## 1. Product lift

On the two-parameter formal disk consider

\[
 \sigma(a)=a^p,
 \qquad
 \sigma(\mu)=(1+\mu)^p-1.                                \tag{1.1}
\]

The Airy Hasse page has

\[
 [a^p]\sigma(a)=1.                                       \tag{1.2}
\]

For `1<=k<p`, the Kummer cross coefficients satisfy

\[
 \frac1p[\mu^k]\sigma(\mu)
 =\frac1p\binom pk
 \equiv\frac{(-1)^{k-1}}k\pmod p.                        \tag{1.3}
\]

They are all `p`-adic units.  The terminal coefficient
`[mu^p]sigma(mu)=1` is also a unit on the pure Frobenius page.

## 2. Mixed associated graded

The first mixed monomial obtained from the product of the Airy and Kummer
coordinates is

\[
 \sigma(a)\sigma(\mu)
 =a^p\sum_{k=1}^p\binom pk\mu^k.                          \tag{2.1}
\]

After applying the Airy order-`p` Hasse operator and dividing the interior
Kummer coefficients by their canonical factor `p`, the mixed coefficient
is

\[
 \boxed{\frac1p[a^p\mu^k]
        \bigl(\sigma(a)\sigma(\mu)\bigr)
        =\frac1p\binom pk\in\mathbb Z_p^\times}           \tag{2.2}
\]

for every `1<=k<p`.  Thus the normalized mixed associated graded is the
tensor product of two unit maps.

In derived language, the filtered complex of the product lift is the
external tensor product of the Airy Hasse complex and the Kummer divided
coordinate complex.  Cancelling their unit pages leaves a split acyclic
box.  Its spectral sequence has no new nonunit `d_2`.

## 3. Why an unnormalized `p` is not gain

Before dividing the Kummer page, every interior coefficient in (2.1) is
divisible by `p`.  That factor is exactly the one already used to define
the integral divided Kummer polynomial of Note 858.  Retaining it in the
mixed determinant counts the same comparison factor twice.  Formula (2.2)
shows that primitive saturation removes it.

The same applies to the `p!` in an ordinary order-`p` Airy derivative:
Note 862 removes it by Hasse normalization.  Multiplying these two
unnormalized factors cannot turn either into residual arithmetic content.

## 4. Remaining local object

A useful mixed class must measure failure of product splitting.  Concretely
one needs a filtered extension

\[
 0\longrightarrow E_{\rm Airy}\longrightarrow E_{\rm mix}
 \longrightarrow K_{\rm Kum}\longrightarrow0             \tag{4.1}
\]

whose extension class depends on the Padé residual and whose associated
`d_2` is nonzero and nonunit after both unit pages are cancelled.  Neither
the coordinate product (1.1), the ordinary tensor product, nor a scalar
bordered determinant defines such an extension.

This is exactly the relative `K_2`/Yoneda-type carrier isolated in Notes
451, 575, and 587.  The current calculation proves that it is genuinely new
geometric data, not a higher Taylor coefficient hidden in the existing
product Frobenius.

