# Common-source Kummer (phi,N) and Tate-twist audit

Date: 2026-11-27

## Verdict

Let `M=Z<g,u,v>` and let the primitive logarithmic monodromy be

```text
N(u)=g,  N(g)=N(v)=0.
```

The semistable relation `N phi=p phi N` does not provide an extra adjustable
resonance.  Its general matrix is

```text
phi = [lambda  a        b]
      [0       p lambda 0]
      [0       c        d].
```

Preserving the source/torus weight filtration forces `a=b=0`.  Requiring the
two toric labels to have the same Frobenius weight without mixing forces
`c=0,d=p lambda`.  Hence the only typed family is

```text
phi=lambda*diag(1,p,p),
```

which is an ordinary Tate twist of the original slope pattern.  A scalar
Frobenius `p^a I_3` is incompatible with nonzero monodromy: the relation
would read `p^a N=p^(a+1)N`.

Two natural integral normalizations of the associated total complex have
the same rational complex but move their `p`-torsion between degrees.  Their
degree-one comparison has index `p^3`.  In either normalization the free
cohomology has ranks `(1,1,0)`, so a full rank-three CommonRoy return is
impossible.  The moved torsion is a lattice-normalization cost, not a new
arithmetic gain.

```text
PHIN_GENERAL_FORM: [[lambda,a,b],[0,p*lambda,0],[0,c,d]]
WEIGHT_PRESERVING_EQUAL_TORIC_FORM: lambda*diag(1,p,p)
NONZERO_MONODROMY_WITH_SCALAR_FROBENIUS: IMPOSSIBLE
TOTAL_COMPLEX_FREE_RANKS: (1,1,0)
NORMALIZATION_COMPARISON_INDEX: p^3
FULL_RANK3_COMMONROY_RETURN: IMPOSSIBLE
F_V_TATE_TWIST_POST_RETURN_NET: ZERO
SCHANUEL_PROVED: FALSE
```

## Integral total complexes

Put `phi=diag(1,p,p)`, `f_r=phi-p^r I`, and use
`N f_r=p f_(r-1) N`.  The first normalization is

```text
C_A^0=M --(f_1,N)--> M+M --(N,-p f_0)--> M=C_A^2.
```

Its integral cohomology is

```text
H_A^0 = Z,
H_A^1 = Z + Z/(p-1),
H_A^2 = (Z/[p(p-1)])^2,
```

with nonzero Smith factors

```text
SNF(d_A^0)=(1,p-1),
SNF(d_A^1)=(1,p(p-1),p(p-1)).
```

The second normalization is

```text
C_B^0=M --(f_1,pN)--> M+M --(N,-f_0)--> M=C_B^2,
```

and has

```text
H_B^0 = Z,
H_B^1 = Z + Z/[p(p-1)],
H_B^2 = (Z/(p-1))^2,
SNF(d_B^0)=(1,p(p-1)),
SNF(d_B^1)=(1,p-1,p-1).
```

The rational chain isomorphism multiplies the second middle summand by `p`.
Its determinant is `p^3`.  Thus the apparent change in `p`-torsion is paid
exactly by the integral comparison index.

## Labels and Tate twists

A primitive rank-one monodromy on the toric plane selects one combination
of the two logarithm labels and leaves one independent toric direction.
Accordingly the total complex has only one free returned direction in each
of degrees zero and one.  Making both toric labels resonant with the source
would require a scalar Frobenius and therefore force `N=0`, deleting the
logarithmic extension mechanism.

A Tate twist `phi_b=p^b phi` shifts all slopes together and does not alter
their difference.  Its determinant height is a uniform lattice factor and
is paid on return.  For the untwisted model,

```text
F=diag(1,p,p),  V=diag(p,1,1),  FV=pI_3,
v_p(det F)+v_p(det V)-v_p(det(pI_3))=2+1-3=0.
```

The same cancellation persists after every common Tate twist.  Therefore a
genuine positive supplier would need a different geometric object, not a
renormalization of this `(phi,N)` module.

## Reproduction

Run:

```powershell
python check_t4_kummer36_phin_tate_twist.py
```

The checker verifies the parameterization, both total complexes, their Smith
factors and cohomology, the comparison index, and the F/V ledger.
