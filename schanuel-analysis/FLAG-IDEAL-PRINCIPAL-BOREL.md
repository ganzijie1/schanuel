# The nested-tail flag ideal is principal Borel

## 1. Dominance description

Put `n=A+1` and order the variables as

```text
y_(2i)=p_i,       y_(2i+1)=r_i,       0<=i<n.
```

Let

```text
g_n = product_(i=0)^(n-1) p_i^2.
```

Its interleaved exponent vector is `(2,0,2,0,...,2,0)`, with cumulative
sums

```text
2,2,4,4,...,2n,2n.                                    (1)
```

A right Borel move replaces one factor `y_i` by `y_j` with `j>i`.
The classical dominance criterion says that a degree-`2n` monomial `y^d`
is obtainable from `g_n` by right Borel moves exactly when every cumulative
sum of `d` is at most (1). By the lattice-path calculation, these are
precisely the nested-tail flag monomials. Therefore

```text
K_A = T_0^2 T_1^2 ... T_A^2 = Borel_right(g_n).        (2)
```

Equivalently, after reversing the variable order, `K_A` is an ordinary
principal strongly stable ideal.

## 2. Homological consequence

Stable monomial ideals have the Eliahou--Kervaire linear free resolution.
For (2), its basis and differential are completely combinatorial: first
syzygies are unit transfers between Borel-related generators, and every
higher compatibility is assembled from these transfers. In monomial bases
the differential entries are variables with coefficients `0,+1,-1`.

Consequently the target flag ideal has an integral, torsion-free
straightening complex. Neither factorials nor spectral collision factors are
intrinsic to the target. Such factors can enter only when this Borel/EK
complex is lifted through the structured orbit-minor map.

This improves the lattice-path toric description in two ways:

1. it controls the ideal itself, not only the toric relations of its base
   ring;
2. it supplies all higher syzygies, so a source lift need not establish
   confluence by checking exponentially many tableau paths.

## 3. Exact lifting target

Let `C_EK(K_A)` be the integral Eliahou--Kervaire complex. The remaining
uniform theorem can be stated as a filtered chain-map problem:

```text
orbit Plucker complex  --->  C_EK(K_A),                (3)
```

such that

- degree zero is the orbit-minor coefficient map;
- after inverting spectral scale, node collisions and the shifted-Pascal
  factorial, (3) is termwise onto;
- its mapping cone is acyclic and strict for the additive/tableau
  filtration;
- the Fitting support of its integral homology is contained in those same
  structural divisors.

The exact A=1 determinant proves this after localization in the base case.
The raw-initial rank `8/22` says the chain map cannot send individual orbit
minors directly to EK generators; its degree-zero entries must be Plucker
cancellation combinations.

This formulation isolates the desired global cancellation: the target
resolution is already unimodular, so repeated contents from separate graded
blocks must cancel inside the mapping cone rather than be estimated one by
one.

On the quadratic model curve the source of this chain map can be written
integrally in the one-variable lattice `Z[V]_(<2n)`, with explicit columns
given by shifted-Pascal coefficients and the quadratic substitutions
`phi_m(V)=m(V^2-1)+V`. See
`UNIVARIATE-CURVE-QUOTIENT-EXTERIOR-MAP.md`.
