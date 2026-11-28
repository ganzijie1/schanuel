# Falling-Stirling additive symbol

## 1. Forward-difference Jordan form

Let `F_n` be the signed first-kind Stirling matrix whose column `k` is the
monomial expansion of the falling factorial

```text
x^(under k)=x(x-1)...(x-k+1).
```

Forward difference satisfies

```text
(P_n-I)F_n=F_nK_n.
```

The matrices `F_n,F_n^(-1)` are integral unimodular, and every spectral block
has the exact factorization

```text
pI+lambda rP_n
 = F_n ((p+lambda r)I+lambda rK_n) F_n^(-1).           (1)
```

Unlike the backward-difference form, (1) places the Borel move in the
off-diagonal edge: `p` only stays, while `r` may stay or lower one jet.

## 2. Additive degree drop

Put

```text
E_i=A_i direct_sum(F_n).
```

If `Q_k(T)=T(T-1)...(T-k+1)`, then the `(m,k,epsilon)` column of `E_i` is

```text
V^epsilon Q_k(partial_Z) Z^i |_(Z=phi_m(V)).           (2)
```

For `k=0`, (2) has additive degree `i`.  For every `k>=1`, `Q_k` has zero
constant term, so (2) has `Z`-degree at most `i-1`.  After the quadratic
substitution its output degree is at most `2(i-1)+epsilon`.

The spectral-colour column after (1) is

```text
(p_i+lambda r_i) E_(i,k)+lambda r_i k E_(i,k-1).       (3)
```

Consequently its top output symbol has the exact support

```text
k=0:  (p_i+lambda r_i) [phi_m^i V^epsilon]_top,
k=1:  lambda r_i       [phi_m^i V^epsilon]_top,
k>=2: 0.                                                     (4)
```

Thus every new additive layer interacts with the old filtration through only
two adjacent jet columns per `(node,epsilon)` block.

## 3. The top Koszul packet

For `i>0`, node zero has no component in output degrees `2i,2i+1`.  At node
`m=1` the two surviving columns in (4), separately for `epsilon=0,1`, are

```text
[p_i+q r_i, q r_i].                                    (5)
```

They generate the full linear ideal `(p_i,r_i)` after inverting the spectral
scale `q`.  The two multiplier values have disjoint top output rows, so the
top quotient contributes the square

```text
(p_i,r_i)^2.                                           (6)
```

This is precisely the new quadratic factor expected from the transversal
identity `K_A=T_0^2...T_A^2`.  Nodes two and the remaining columns supply
additional Plucker charts but are not needed to identify the symbol ideal.

## 4. Mixed-layer mapping-cone target

The full transformed matrix is

```text
sum_i E_i direct_sum_(m,epsilon)
  ((p_i+q^m r_i)I+q^m r_iK_n),                         (7)
```

followed by one unimodular right change.  Filter (7) by output degree.  Its
successive symbol has:

- a two-row Koszul packet (5) for the new coefficient pair;
- all jets `k>=2` already in the preceding output filtration;
- only adjacent lowering arrows from the new packet into the old one.

Therefore the unresolved Rees strictness is no longer an arbitrary Plucker
specialization.  It is the assertion that iterated two-row Koszul mapping
cones for (5), with the adjacent arrows in (7), remain strict and have the
principal-Borel target.  This is the source-side analogue of the
Eliahou--Kervaire differential: replacing `p_i` by `r_i` is literally one
lowering path.

The symbol computation proves the associated-graded shape, but a chain
homotopy or regular-sequence argument is still needed to show that lower
terms introduce no extension torsion.
