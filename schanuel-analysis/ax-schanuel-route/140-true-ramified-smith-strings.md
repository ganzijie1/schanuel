# True ramified Smith strings through degree three

## 1. Global-minimum DVR pivots

The direct eliminator of note 139 has a Smith mode.  At each stage it
chooses an entry of minimum `rho`-valuation in the entire remaining
submatrix.  That entry divides every remaining entry in the DVR.  Exact row
and column operations clear its row and column, after which the process
repeats.

The resulting diagonal valuations are nondecreasing and form the Smith
exponents.  Their sum agrees with the independently computed determinant
valuation in every sector.

## 2. Exact profiles

For `L=1`, the angular-even and angular-odd histograms are

```text
even: {0:16, 1:2},
odd:  {0:14, 1:4}.                              (2.1)
```

For `L=2` they are

```text
even: {0:75,1:12,3:8,4:4,5:5,6:4,8:3,9:1,12:1},
odd:  {0:74,1:12,3:8,4:6,5:7,8:1,9:1,10:1,11:1,13:1}.
                                                        (2.2)
```

For `L=3`:

```text
even:
 {0:172,1:30,2:6,3:19,4:22,5:32,6:15,7:16,8:24,
  9:9,10:10,11:3,12:11,13:5,14:4,15:4,16:3,17:1,
  19:2,20:3,21:1};

odd:
 {0:172,1:30,2:6,3:20,4:20,5:35,6:13,7:18,8:24,
  9:10,10:7,11:5,12:9,13:5,14:4,15:5,17:3,18:3,
  21:1,22:1,28:1}.                              (2.3)
```

The counts sum to the sector sizes and their weighted sums are respectively
`1452` and `1448` in (2.3).

## 3. Agreement with the Cartier obstruction complex

Let

```text
tau_j=#{Smith exponents >=j}.                   (3.1)
```

The exact ramified profiles begin as follows:

```text
L=1: even (2,0),       odd (4,0);
L=2: even (38,26,26),  odd (38,26,26);
L=3: even (220,190,184), odd (220,190,184).      (3.2)
```

These are exactly the first three recursive nullity increments produced by
the genuine depth-one Cartier components over `F_3`.  In particular the
number of unit Smith factors equals the rank of the true associated-graded
matrix:

```text
L=1: 30 units;
L=2: 149 units;
L=3: 344 units.                                 (3.3)
```

This equality is expected at the first layer.  The agreement of the next
two tail counts is exact computational evidence, not yet an all-degree
theorem.  Beyond those layers the equal-characteristic recursion cannot be
trusted because it omits mixed-characteristic carries.

## 4. Refined target

### TARGET CARRY-AWARE SMITH COMPLEX

Construct a filtered four-state complex over
`Z_3[rho]/(rho^2-3)` whose spectral sequence has:

1. the Cartier automaton as its first page;
2. the Koszul--Veronese obstruction maps as its first differentials;
3. explicit Bockstein maps encoding every `3=rho^2` carry;
4. finite Smith strings with the histograms above in degrees at most three.

Proving termination of every such string for arbitrary `L` is equivalent
to the remaining all-degree terminal nonvanishing statement.  The exact
profiles show that this target is stronger than a determinant-valuation
formula and is the appropriate chain-level object.
