# Smith--Plucker audit of the signed near-return packet

## 1. Collinear rank ceiling

Fix a primitive signed direction `(m,n)` and put

```text
L=mX+nY,  c=2^m 3^n.
```

Every member of the packet has the form

```text
q_(ell,k)(X,Y)=(D^kP)(ell L,c^ell) in Q[L].       (1)
```

Consequently, if `deg_Z(P)<=A`, then

```text
rank_Q span{q_(ell,k):ell,k} <= A+1.               (2)
```

The nominal `L_packet*K` small values therefore do not give that many
polynomial directions.  At Roy scale, `K=N^s0` is already larger than
`A=N^t0`; increasing the packet length cannot raise the rank after `(2)`
saturates.

## 2. Injection into a hypothetical curve

Let `G in Q[X,Y]` be irreducible with `G(log 2,log 3)=0`.  The map

```text
Q[L] -> Q[X,Y]/(G)                                (3)
```

is injective.  Otherwise `G` divides a nonzero polynomial in `L`; by
irreducibility, `G` is a line `L-alpha` with algebraic `alpha`.  At the
target this says

```text
alpha=m log 2+n log 3=log(2^m3^n).
```

The right side is nonzero and transcendental by Lindemann--Weierstrass,
whereas `alpha` is algebraic, a contradiction.  Thus the pure packet has no
curve-induced rational rank drop.

There is a stronger finite-degree statement.  Choose an integral linear
coordinate `H` complementary to primitive `L`, and let

```text
d=deg_H G(L,H).
```

Then reduction modulo `G` is injective on

```text
S_(d-1)=sum_(r=0)^(d-1) H^r Q[L].                 (4)
```

Indeed no nonzero polynomial of `H`-degree below `d` can be divisible by
`G`.  Hence a Macaulay construction using packet generators and transverse
multipliers only through degree `d-1` has exactly the same certificate
preimage modulo syzygies before and after curve reduction.  Its rank-one
quotient cannot acquire a curve advantage.

## 3. Exact computations

`computations/signed_return_packet.py` clears the rational powers from
negative shifts minimally, makes each generator primitive, and computes the
same Smith--Gram quotient in the plane and modulo

```text
G=V^2-U-1.
```

The base near return is `(m,n)=(8,-5)`.  For transverse multipliers
`span{1,V}`, which stay below `deg_V G=2`, every available quotient satisfies

```text
log covol(curve)-log covol(ambient)=0             (5)
```

exactly, across both origin-filtered samples, all packet lengths, and all
jet counts tested.  This is the computational instance of `(4)`.

Once `V^2` is admitted, the curve becomes visible.  In the asymptotically
relevant saturated-jet regime, the first sample

```text
(A,B,T)=(3,2,7), K=7
```

has curve advantages for packet lengths `1,...,8` alternating only between
approximately `-0.274` and `-0.277`: there is no accumulation with packet
length.

For the LLL-short sample `(A,B,T)=(4,3,12), K=8`, the values for packet
lengths `1,...,7` are

```text
-0.277, -0.274, -0.699, -7.343, -12.416, -12.752, -14.074.   (6)
```

This looks cumulative.  It is not a consequence of the origin filtration
alone: replacing the LLL-short vector by another primitive vector in the
same exact kernel gives, for lengths `1,...,5`,

```text
-0.274, -0.340, -0.682, -0.625, -0.571.           (7)
```

The large values in `(6)` therefore detect additional Hermite--Pade-type
structure of that particular short vector, not a universal theorem for
`F_T`.

The conclusion persists even inside one LLL-reduced short basis.  For
`(A,B,T)=(4,3,12)`, packet length `4`, and `K=8`, its eight basis vectors
have heights and curve advantages

```text
height: 45,    45,    192,   159,   117,   342,   294,   2250
gain:  -7.343, -0.456, -0.366,-0.766,-0.301,-0.277,-0.274,-1.028.
```

Thus neither shortness nor membership in an LLL-short basis explains the
exceptional first vector.

That vector satisfies the reciprocal symmetry

```text
W^B P(-Z,W^(-1))=P(Z,W),
```

equivalently `f(-z)=exp(-Bz)f(z)`.  But replacing the one-sided packet by
the symmetric packet `ell=+-1,+-2` reduces the gains to about `-0.286` and
`-0.274`.  Reciprocal symmetry is therefore not the missing accumulation
mechanism either.

## 4. Consequence

Signed near returns remain analytically useful: they strengthen all values
in the packet at a lower-order denominator cost.  Algebraically, however, a
single collinear packet cannot by itself create new curve directions.  A
valid closing argument must add one of the following:

1. transverse multipliers of degree at least `deg_H G`, together with a
   bound showing their Plucker gain grows at the critical scale;
2. a second genuinely noncollinear small direction;
3. a theorem that Waldschmidt's *selected* auxiliary polynomial has the
   special Hermite--Pade structure seen in `(6)`, with a uniform asymptotic
   exterior-divisor estimate.

Counting the `N^(a+s0)` packet values without one of these inputs is invalid.

A fourth escape, developed separately in `TWO-DIRECTION-RETURN-PACKET.md`,
uses two consecutive continued-fraction directions.  It genuinely restores
two-dimensional ambient rank and is not covered by this collinear no-go.
