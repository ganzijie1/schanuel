# Differential saturation of a torsion boundary class

## 1. The stable annihilator

Let `A` be a noetherian characteristic-zero algebra with derivation `R`,
and let `(M,nabla)` be a finite differential `A`-module:

```text
nabla(a m)=R(a)m+a nabla(m).                                (1.1)
```

For `m in M` define

```text
J_infty(m)={a in A: a nabla^q(m)=0 for every q>=0}.         (1.2)
```

### THEOREM 1.1 -- DIFFERENTIAL ANNIHILATOR

`J_infty(m)` is an `R`-stable ideal.  Its zero set is the smallest closed
support on which the entire cyclic differential module

```text
A<nabla>m=sum_(q>=0) A nabla^q(m)                           (1.3)
```

can live.

### Proof

It is the intersection of the annihilator ideals of all `nabla^q(m)`, so
it is an ideal.  If `a in J_infty(m)`, then for every `q`,

```text
0=nabla(a nabla^q m)
 =R(a)nabla^q m+a nabla^(q+1)m
 =R(a)nabla^q m.                                           (1.4)
```

Thus `R(a) in J_infty(m)`.  The annihilator of the module (1.3) is exactly
(1.2), which proves the support assertion. QED.

If a boundary class survives at the counterexample point `p`, then
`p in V(J_infty(m))`.  Hence a genuinely compatible infinite tower of
torsion classes automatically produces an algebraic `R`-invariant support
containing `p`.

## 2. Finite differential saturation

For `T>=1` put

```text
J_T(m)=intersection_(0<=q<T) Ann_A(nabla^q m).              (2.1)
```

Then `J_(T+1) subset J_T` and

```text
R(J_(T+1)) subset J_T.                                     (2.2)
```

The inclusion follows from the same calculation as (1.4), without the last
derivative.  Thus the failure of finite-order invariance is confined to one
terminal derivative, exactly paralleling the top-radial commutator in notes
214 and 218.

Because `A` is noetherian, the *ascending* chain of differential modules

```text
M_T=sum_(0<=q<T) A nabla^q m                               (2.3)
```

stabilizes for a fixed class `m`.  Once it stabilizes, `J_T(m)=J_infty(m)`
and Theorem 1.1 applies.  Therefore the remaining difficulty in note 223 is
not infinite differential algebra for one fixed coherent class.  It is that
the first pointed torsion class may change with the auxiliary degree `L`
and jet cutoff `T`; no uniform stabilization index or compatible inverse
system has yet been proved.

## 3. A dimension trap that must not be used

It is false that saturating a `d`-dimensional algebraic support under one
algebraic vector field always has Zariski dimension at most `d+1`.  The
radial field itself supplies the counterexample: the orbit of one point

```text
u -> (u c,exp(u c))                                        (3.1)
```

has Zariski closure `L_c x G_m^m` of dimension `m+1` by note 186.

Consequently the fact that generic Spencer homology is supported on the
proper tangency locus `Z(theta_R)` in note 223 does not by itself yield a
forbidden support of dimension at most `m`.  Differential saturation may
expand that locus into the natural or higher radial envelope.

## 4. Reduced high-envelope target

To eliminate the branch `dim E_R(W)>=m+2`, it is enough to prove one of the
following effective statements for the pointed boundary modules:

1. a uniform polynomial bound on the stabilization index of (2.3), small
   enough for the available radial cutoff, together with a bound forcing
   `dim V(J_infty)<=m`; or
2. a compatible inverse system of first-survival classes whose limit has
   nonzero germ at `p`, followed by an Ax--Schanuel classification of its
   stable support; or
3. an arithmetic estimate showing that every class supported on the
   nonminimal envelope has lower Hilbert rank and height and can be removed
   before forming the pointed Plucker coordinate.

Theorem 1.1 supplies the exact invariant ideal once compatibility or
stabilization is available.  Generic Spencer contraction alone supplies
neither, and no dimension-of-flow shortcut replaces them.

