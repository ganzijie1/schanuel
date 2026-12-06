# The endpoint quotient is a two-level Newton moment map

Status: a uniform moment formula for the four rows at the first boundary
jump, an exact obstruction to a literal depth-two closure, and a two-prime
finite audit for `2<=L<=5`.  The finite rank limitation recorded here has
since been removed: Note 1050 proves rank four modulo all earlier rows for
every `L>=2` by a uniform transpose--Smith argument.

## 1. The four endpoint rows

Put

```text
q*=2L+2,      E_L={-3L,-3L+1,3L-1,3L}.
```

For a transformed source column `c=(i,j,u,v)`, write

```text
e=i-j,   r=min(i,j),   delta=L-e-r,
(1+x)^|e| (2+x)^r = sum_h a_h(e,r) x^h.             (1.1)
```

At the positive endpoint `n=3L-d`, `d=0,1`, the exact transformed entry is

```text
Phi_(+,d)(c)
 = q*! sum_(h,s) a_h(e,r)
       [u! S(p,u)] [v! S(s,v)] / (p!s!),             (1.2)

p=q*-r-h-s,
2r+delta+h+2s=d+2,   p>=u,   s>=v.                  (1.3)
```

There is at most one `s` for each `h`.  The negative functionals are the
reflections

```text
Phi_(-,d)(i,j,u,v)=Phi_(+,d)(j,i,v,u).               (1.4)
```

Equations (1.2)--(1.4) follow directly by putting
`n=e+p-s` and `q*=r+h+p+s` in the coefficient formula.  In particular,
they are an identity over the integers, not an interpolation of finite
rank data.

## 2. These are Newtonized versions of the 1040 moments

The factors in (1.2) are discrete moments:

```text
u! S(p,u) = Delta^u X^p |_(X=0),
sum_(p>=0) u!S(p,u)t^p/p! = (exp(t)-1)^u.            (2.1)
```

Thus the node-power/Vandermonde layer of Note 1040 becomes the Stirling
layer (2.1) after the forward-difference change of source coordinates used
by the coupled Newton filtration.  The Hilbert factor in Note 1040 is the
subsequent Cauchy moment transform

```text
x^j |--> ( integral_0^1 x^(r+j) dx )_r
        = (1/(r+j+1))_r.                             (2.2)
```

Every square Hilbert minor is nonzero.  Hence on an isolated ray (2.2)
changes coordinates on a finite polynomial space but does not create the
endpoint rank.  The genuinely coupled information is instead that the four
functionals (1.2)--(1.4) are evaluated on

```text
B_(q*-1)=ker(rows of degrees <q*).                   (2.3)
```

This cleanly locates the relation with Note 1040: its
Hilbert--Vandermonde factorization supplies the same moment coordinates
before transverse gluing, while the quotient by (2.3) is the missing
`Z/W` compatibility step.

There is also a useful rank computation that avoids choosing a basis of
the large kernel (2.3).  If `A_<` denotes all earlier rows and `E` the four
endpoint rows, then

```text
rank(E | B_(q*-1)) = rank([A_<;E])-rank(A_<).        (2.4)
```

This is the endpoint Schur rank, expressed invariantly rather than through
an RREF-dependent family of Pluecker circuits.

## 3. A depth-two-only closure is impossible

Define the defect depth of a positive endpoint summand by

```text
D=2r+delta+h+2s.                                    (3.1)
```

Equation (1.3) proves the sharp support identities

```text
Phi_(+,0): D=2,        Phi_(+,1): D=3,               (3.2)
```

and the same holds after reflection.  Therefore the two outer rows
`+/-3L` are literal depth-two Newton moments, but the adjacent rows
`+/-(3L-1)` are literal depth-three moments.  No construction retaining
only `D<=2` summands can produce a four-dimensional endpoint block: it
annihilates both adjacent endpoint coordinates identically.

This does not rule out circuits whose *column support* is informally called
the depth-two collision fan; cancellations can mix several summands from
one column.  It does rule out the stronger and tempting claim that all four
quotient coordinates themselves are depth-two moment functionals.  The
correct local target is the two-level `D=2,3` fan.

## 4. Finite nondegeneracy audit

Run

```text
python tools/check-first-defect-endpoint-moments.py
```

For `L=2,3,4,5` and the primes `1000003,1000033`, the checker:

1. compares (1.2) with every direct transformed coefficient;
2. audits reflection (1.4);
3. verifies that `A_<` has full row rank; and
4. obtains `rank([A_<;E])-rank(A_<)=4`.

The old-boundary dimensions are respectively `94,348,901,1916`.  Formula
(2.4) proves that no choice of their bases affects the reported endpoint
rank.  Agreement at two primes is strong finite evidence, but the remaining
all-`L` problem is to construct a symbolic right inverse for these four
two-level moments on (2.3), and then iterate that construction after later
boundary jumps.
