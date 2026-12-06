# Terminal-layer quotient rank profile

## Exact computation

Let T=(L+1)(2L+1). Compare the row space using q<T-1 with the row space
after adding the final layer q=T-1. Exact ranks over the prime field of order
1000003 give:

```text
L   columns   previous rank   final-layer rows   increment   final rank
1      36          27                13              9          36
2     225         208                33             17         225
3     784         761                61             23         784
4    2025        2012                97             13        2025
5    4356        4356               141              0        4356
```

The final-layer rows are linearly independent by themselves in all five
cases. The increment is the dimension of their image in the quotient by the
previous row space. At L=5 the previous layers already have full rank, so the
last layer contributes no new quotient direction.

## Consequence

The terminal object is not a two-dimensional endpoint block. It is a full
last-layer quotient whose dimension depends on L and can be nonmonotone. The
Gorenstein endpoint classes are distinguished vectors inside this quotient,
not the whole quotient.

Therefore the universal terminal determinant must be formulated as a
quotient-minor statement:

    det( last-layer rows modulo previous rows ) != 0.

The quotient basis should be constructed by the Hahn/Gorenstein dual of the
interior Koszul complex, after the Pascal normalization and defect elimination.

## Status

`EVIDENCE`: exact terminal quotient ranks for L=1,2,3,4,5.

`CORRECTION`: terminal homology is higher-dimensional before the pointed
anchor projection; it cannot be identified with only two endpoint vectors.

`TARGET`: derive a universal quotient-minor formula and prove the pointed
anchor has nonzero projection in it.
