# 701. Lower/upper chart 的显式 overlap chain map

## 1. Chart matrices

在 lower chart 中，vertical differential 为

```text
delta_low = z J(s),
J(s)=[[-s,-1],[s^2,s]].
```

在 upper chart 中使用

```text
s_up=1/s,       z_up=s^2 z,
delta_up=z_up J(1/s).
```

令

```text
S=[[0,1],[1,0]].
```

## 2. Exact overlap identity

直接矩阵乘法得到

```text
S J(1/s) S = -s^(-2) J(s),
```

因此

```text
S delta_up S = -delta_low.                      (2.1)
```

常数矩阵 `S` 是可逆的，负号可由 upper chart 复形的 degree-one sign
convention 吸收。故 lower/upper vertical complexes 在 overlap 上严格链同构。

### 证明

把

```text
J(s)=(-1,s)^T (s,1)
```

写成 rank-one 外积。交换矩阵满足

```text
S(-1,1/s)^T = -s^(-1)(-1,s)^T,
(1/s,1)S = s^(-1)(s,1),
```

两式相乘得到 `S J(1/s) S=-s^(-2)J(s)`；再乘 `z_up=s^2z` 即得 (2.1)。

## 3. Weyl/Appell extension

频率 lowering operator `Q=P(D_z)` 在 reflection 下满足

```text
Q R = (-1)^B R Q,
```

而 canonical raising operator `X=zP'(D_z)^(-1)` 由同一个 reflection 送到 upper
chart 的 raising operator，差异只是同一强制 parity sign。故把 `S` 与频率
reflection `R` 张量起来，(2.1) 同时交织 `Q`、`X` 和 vertical differential。

这给出了 Note 212 Target 1.1 所需 overlap chain map 的显式候选，而非只在
associated graded 上的映射。

## 4. Reflected finite truncation

在 `q0<B` 时，Note 700 已证明有限频率盒 `(exp(A)-1)^u` 没有截断关系；因此
上述 overlap 同构不会在 reflected order 产生新的 finite-box kernel。Note 74
的 `H_m^1=0` 再排除 punctured-cone 的额外 Cech 类，剩余 vertex term 仍是
已知的 rectangle Koszul correction。

因此在 reflected pair 的局部计算中，唯一还需检查的是 frequency reflection
`R` 对选定 arithmetic/terminal row lattice 的整性，而不是 chart overlap 的
存在性。

## 5. Exact symbolic audit

`tools/check-overlap-chain-map.py` 在 `Q(s,z)` 中验证 (2.1)，并验证 kernel
line `(1,-s)^T` 与 upper kernel line 在 `S` 下相差单位 `-s^(-1)`。
