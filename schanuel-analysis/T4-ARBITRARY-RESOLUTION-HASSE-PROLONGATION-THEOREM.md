# Hasse--Schmidt prolongation of an arbitrary fixed relation resolution

Date: 2026-11-26

## 1. The theorem

Let `S` be a characteristic-zero polynomial ring with derivation `delta`,
and let

```text
... -> F_2 --d_2--> F_1 --d_1--> F_0
```

be any fixed finite based free complex over `S`.  For a polynomial matrix
`A` and `k>=0`, define its ordinary jet prolongation by the lower-triangular
block matrix

```text
J_k(A)_(r,b)=binom(r,b) delta^(r-b)(A),   0<=b<=r<=k,
J_k(A)_(r,b)=0,                           b>r.        (1.1)
```

Then for every pair of composable polynomial matrices,

```text
J_k(A) J_k(B)=J_k(AB).                                (1.2)
```

Consequently `J_k(d_i)J_k(d_(i+1))=0` for every differential and every
jet order `k`.  This is an exact all-order coherence theorem for an
arbitrary fixed free resolution.  It does not require the relation ideal to
be invariant under `delta`; the off-diagonal derivative blocks retain the
non-tangency defects rather than forcing them to vanish on `H_0`.

## 2. Proof of functoriality

The `(r,b)` block of the left side of (1.2) is

```text
sum_(s=b)^r binom(r,s)binom(s,b)
  delta^(r-s)(A) delta^(s-b)(B).                     (2.1)
```

Use

```text
binom(r,s)binom(s,b)=binom(r,b)binom(r-b,s-b).
```

The remaining sum is the order `r-b` Leibniz formula for `delta^(r-b)(AB)`.
This proves (1.2).  Applying it to `d_i d_(i+1)=0` proves square-zero in
every homological degree simultaneously.  In particular, the coefficient
`2` in the previously checked second-jet Koszul identity is one instance
of the binomial coefficients forced by (2.1), not special Koszul data.

## 3. Height for a fixed relation model

Fix the relation prime, its based resolution and a Roy node direction
`delta_m` with `||m||_infinity<=M`.  The fixed-relation estimate gives, for
each matrix entry,

```text
||delta_m^a(d_i)||_1
 <= C_p(C_p(M+1))^a(a+1)^D.                          (3.1)
```

A column of `J_k(d_i)` contains one block for each `r=b,...,k`.  Combining
(1.1) and (3.1), and bounding every binomial coefficient by `2^k`, gives

```text
log(1+||J_k(d_i)||_1)
 =O_p(k log(M+1)+k+log(k+1)).                        (3.2)
```

The number and ranks of the resolution modules are fixed after the contrary
relation model is fixed, so they change only the implicit constant.  With

```text
k<=N^s0,  M<=N^s1,  s0=32/25<u=27/20,
```

(3.2) is `o(N^u)`.  Thus all jet orders required by the Roy box can be
carried through the complete fixed resolution without a Hilbert-rank
multiplier and without destroying smallness.

This improves the earlier fixed-`k=2` result in two directions: jet order is
arbitrary, and the complex need not be Koszul.  It also supplies a canonical
finite stencil: the only arrows are the displayed derivative blocks of the
fixed matrices, so there is no unbounded choice of a syzygy preimage.

## 4. What remains outside the theorem

The theorem does not prove that the prolonged complex is a free resolution
of a differential quotient on `H_0`; non-tangency generally makes that
statement false.  Its role is instead to preserve the ambient complex and
all conormal defects before evaluation.

It also does not by itself prove:

1. integral saturation or BIR/FFR hypotheses for every relation prime;
2. compatibility of `J_k(d)` with every multiplier and four-face cutoff;
3. a joint all-parameter collar theorem when `k,M,R,B,q` all grow;
4. construction of the actual T2--T4 based maps and weighted Gram;
5. Gate G, Gate I, or Schanuel's conjecture.

The remaining Gate G problem is therefore no longer “invent arbitrary
higher coherence”.  It is to totalize the canonical matrices (1.1) with the
actual production/four-face windows and control saturation and joint cutoff
growth in the original integral bases.

## 5. Checker

`computations/t4_arbitrary_resolution_hasse_prolongation.py` verifies (1.2)
through order five on a non-Koszul Hilbert--Burch complex, checks every
square-zero product, and independently verifies the binomial convolution
identity.  The general theorem is the Leibniz calculation in Section 2;
the finite computation is a regression check, not its proof.
