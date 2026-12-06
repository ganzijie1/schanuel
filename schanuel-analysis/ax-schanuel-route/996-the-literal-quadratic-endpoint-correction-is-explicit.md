# The literal quadratic endpoint correction is explicit

> **NATIVE-SHIFT CORRECTION (Note 997).**  Equations (2.3)--(2.4) are exact.
> Their application is the internal last-two-layer map between source
> cutoff `T_1` and target cutoff `T_1+2`, not an outgoing same-cutoff
> leakage.  In native divided powers this gives the triangular block
> `diag((T_1-1)T_1 Q_2,T_1(T_1+1)Q_2)` with off-diagonal `T_1 Q_1`.

Status: THEOREM for the universal normal-order formula; REDUCTION for the
proper-checkerboard endpoint height ledger.

## 1. Lower-chart decomposition

Use the lower-chart operators of Note 218 and abbreviate

```text
N=z d/dz,       S=s d/ds,
X=u s^2,        Y=a v,
A=Y-X,          C=X+Y.                                    (1.1)
```

Then, in normal-ordered shift form,

```text
Ehat=(S-N)+z A,
Dhat=s^(-1) z^(-1)N+(N-s^(-1)C)-z C.                     (1.2)
```

The negative shift in `Dhat` can affect shift zero and below in a
quadratic expression, but it cannot affect the positive shift-one or
shift-two coefficients.

## 2. Universal quadratic formula

Let

```text
P(e,d)=p20 e^2+p11 ed+p02 d^2+p10 e+p01 d+p00.            (2.1)
```

Normal order the literal operator as

```text
P(Ehat,Dhat)=z^2 Q_2+z Q_1+(nonpositive shifts),          (2.2)
```

where `S,N` in `Q_1` act on everything to their right.

### THEOREM 2.1 -- EXACT POSITIVE-SHIFT COEFFICIENTS

One has

```text
Q_2=p20 A^2-p11 A C+p02 C^2,                              (2.3)

Q_1=p20[2A(S-N)-A-2X]
   +p11[-C S+2Y N+A-s^(-1)AC]
   +p02[-C(2N+1)+2s^(-1)C^2]
   +p10 A-p01 C.                                          (2.4)
```

### Proof

Write `Ehat=E_0+zA` and `Dhat=D_-+D_0-zC`, with

```text
E_0=S-N,       D_0=N-s^(-1)C.                             (2.5)
```

The shift-two coefficient is obtained by multiplying the two positive
shift parts, which gives (2.3).  For shift one, use

```text
N z=z(N+1),       S f=f S+S(f),
S(A)=S(-C)=-2X.                                           (2.6)
```

This gives respectively

```text
[Ehat^2]_1=2A(S-N)-A-2X,
[Ehat Dhat]_1=-C S+2Y N+A-s^(-1)AC,
[Dhat^2]_1=-C(2N+1)+2s^(-1)C^2,                           (2.7)
```

and the linear terms give `A,-C`.  Substitution proves (2.4). QED.

Because `Ehat,Dhat` commute, the same mixed formula is obtained from
`Dhat Ehat`; this is also checked directly by the verifier.

## 3. Consequence for the literal endpoint map

Every entry of the banded Hilbert--Burch matrix of Note 217 is a quadratic
polynomial of the form (2.1).  Equations (2.3)--(2.4), followed by the
native-shift assembly of Note 997, therefore give the literal internal
top-layer matrix; there are no unspecified normal-ordering terms left in
positive degree.

At an input monomial `s^rho z^n`, the operators `S,N` in (2.4) become the
integers `rho,n`.  If the frequency nodes, amplitude weights, and endpoint
orders have height at most `H`, each entry of `Q_1` has logarithmic height

```text
max(h(p_ij))+O(log(H+2)),                                  (3.1)
```

apart from the explicitly displayed power of `s`.  For Note 217 the
individual rational coefficients in `R_h,S_h,M_h` have height `O(log L)`;
the roots appearing in their split quadratics are `O(L)`.  Thus the
universal formula is compatible with an `O(log(L+T))` per-layer ledger.

The remaining work is finite and exact rather than conceptual:

1. substitute every `R_h,S_h,M_h` into (2.3)--(2.4);
2. pass to the simultaneous residue/divided-power bases;
3. record the common denominators and both reflected charts;
4. prove that the actual filtration has `O(L)` layers.

Together with Note 995 this would give an `O(L log(L+T))` local inverse
height.  It still does not supply the global Jacobi intertwiner or the
multicentre adelic metric.

## 4. Verification

`tools/check_literal_quadratic_endpoint.py` applies the differential
operators to generic monomials and verifies the `z^(n+2)` and `z^(n+1)`
coefficients in (2.3)--(2.4), including equality of the two orders in the
mixed product.
