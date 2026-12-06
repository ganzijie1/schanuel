# 755. The factorial envelope is an excess-tableau injection

Note 754's exact data satisfy a stronger bound than the geometric envelope:

```text
|q_(d,nu)(kappa)| <= T_d^nu/nu!,  0<=kappa<=1.                 (1.1)
```

This note identifies the combinatorial statement which would prove (1.1)
and records the first two exact levels of the injection.

## 1. Why the factorial occurs

The leading confluent Vandermonde contains one factor for each cross-block
column pair. The number of these pairs is

```text
T_d=sum_(j<k)m_jm_k,
m_j=d+1-j.                                                     (1.2)
```

Increasing the cusp degree by `nu` amounts, after alternant division, to
placing `nu` indistinguishable excess units into the confluent tableau. If
each unit can be charged to a cross-block pair and the charging is injective
after ordering equal units, the total absolute weight is bounded by

```text
T_d^nu/nu!.                                                    (1.3)
```

This is the exponential generating function of sets of charged defects,
explaining both the factorial envelope and the limit
`Q_d(s/T_d)->exp(s)` in the dimensionless variable of Note 754.

## 2. Levels one and two

At excess one the quotient calculation of Note 751 gives exactly

```text
q_(d,1)=T_d.                                                   (2.1)
```

At excess two, Note 752 gives

```text
q_(d,2)=T_d(T_d-2+kappa)/2.                                   (2.2)
```

For `0<=kappa<=1`,

```text
0<=q_(d,2)<=T_d(T_d-1)/2<T_d^2/2.                             (2.3)
```

The term `T_d(T_d-1)/2` counts two distinct cross-pair charges. The deficit
`T_d(1-kappa)/2` is the collision correction: two charges meeting the same
confluent block do not create a new tableau, and the surviving within-block
deformation has weight `kappa<=1`.

Thus the proposed injection is already exact at levels one and two.

## 3. General alternant formulation

Let `A_d(s;kappa)` be the row-scaled polynomial matrix of Note 753 and let
`Delta_d` be the coefficient of its lowest power `s^(2S_d)`. Expand

```text
det A_d(s;kappa)
 =Delta_d s^(2S_d) sum_(nu>=0) q_(d,nu)(kappa)s^nu.             (3.1)
```

Multilinearity labels a term of excess `nu` by:

- a choice of an excess exponent in each selected column;
- a permutation matching those column terms to derivative rows;
- a confluence class inside each spectral block.

Alternation kills every label with an unresolved repeated exponent. Divide
the surviving label by the leading within-block factorials and cross-block
differences. The required lemma is:

```text
EXCESS-TABLEAU INJECTION.
For every surviving signed label of total excess nu, there is a canonical
unordered nu-tuple of cross-block column pairs. For each tuple, the sum of
absolute normalized weights of all labels in its fibre is at most 1 when
0<=kappa<=1.                                                   (3.2)
```

Summing (3.2) proves (1.1). The fibre formulation is essential: individual
permutation terms can be much larger and cancel before alternant division.

## 4. Consequence for the proof route

Once (3.2) is proved for complete triangles and its polynomial analogue for
Ferrers prefixes, Notes 748 and 754 yield a Markov/ECT chamber of width

```text
epsilon_d >= (log 2 log 3)/T_d = Theta(d^(-4)).                (4.1)
```

Note 750 then supplies `asymp epsilon_d^2 H^4` total Kummer degree in that
chamber. The analytic nonvanishing problem would be closed; only the
primitive arithmetic-content estimate would remain.

## Status

- `THEOREM`: (1.1) is exactly verified for every coefficient through degree
  five at `kappa=1` and through degree four at three additional rational
  parameters.
- `THEOREM`: the injection/count interpretation is proved at excess one and
  two by (2.1)--(2.3).
- `TARGET`: construct the canonical excess-tableau map and prove its fibre
  bound (3.2) for arbitrary excess and arbitrary Ferrers prefixes.

