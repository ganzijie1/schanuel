# 697. 底部频率层的二坐标 disjoint packing

## 1. 底部层

在 missing-edge/Appell 坐标中，令 `c=d=0`。固定差值

```text
s=i-j
```

后，所有列共享最低指数对

```text
(P,Q)=(L+s,L-s).
```

该碰撞纤维只剩下

```text
(1+ab)^r,
```

其中不同列对应的 `r=i+j` 两两不同。系数行 `(ab)^h` 给出矩阵

```text
(binom(r,h))_(h,r),
```

其行列式是非零 Vandermonde：

```text
prod_(r<r') (r'-r) / prod_(h=0)^(N_s-1) h!.
```

## 2. 与二坐标过滤的对应

在 `a,b` 双覆盖中，`t=ab`、`z=a/b`。因此乘以 `(ab)^h` 的首项从

```text
(P,Q)
```

移动到

```text
(P+h,Q+h).
```

换回 `(q,n)`，这就是

```text
(q,n)=(h,s),
```

或者在 Note 696 的二坐标中

```text
(X,Y)=(h+s,h-s).
```

固定 `s` 时这些行形成一条斜率 `-1` 的二坐标链；不同 `s` 的链没有交点。

## 3. 无条件 packing 定理

> **定理（bottom-layer disjoint packing）**
> 对 `c=d=0` 的所有列，存在两两不相交的首项行选择，全部位于 `q<L`，并且每个差值纤维的局部矩阵是非奇异的。底部层共有 `L(L+1)` 列，因此在 radial order `L` 之前完成饱和。

### 证明

对固定 `s`，取 `h=0,...,N_s-1`。Vandermonde 定理给出该纤维的满秩。不同 `s` 的行具有不同 angular label，因此互不相交。由 checkerboard 计数，`N_s<=L` 且

```text
sum_s N_s=L(L+1),
```

恰为底部层列数。QED。

## 4. 对全局 quota 的贡献

该定理验证了 Note 696 的 lower-cone boundary allocation 不是空条件：至少最底部频率层已经有显式的二坐标 disjoint chains。它还说明单一 radial shell 不可能完成 packing；每个非平凡碰撞纤维必须使用一条 radial band。

## 5. 余下层的归纳接口

对 `c+d=C>0`，系数符号是 `s,r` 的二元多项式，且总次数不超过 `L-1`。checkerboard unisolvence 给出每个纤维的局部可移动 wedge；底部层的链可以作为归纳起点。要完成全局定理，只需证明每个新层能在未占用的二坐标 boundary bands 中选择这些 wedges，并保持 band 不交。

这把原来的全局 quota 问题分成：

1. 已完成的 `C=0` 链 packing；
2. 对 `C=1,2,...` 的 band packing 归纳；
3. 最后一个 parity-adapted terminal comb 的边界收尾。
