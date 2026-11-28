# T4 多生成元余法 syzygy mapping-cone 审计

日期：2026-11-25

## 1. 结论与严格范围

在整数多项式环

```text
S=Z[U,V,W],
f=V-U^2,
g=W-UV,
I=(f,g)
```

中，`I` 是真正的二生成元素理想，且有非平凡 Koszul syzygy
`(g,-f)`。商映射

```text
S/I -> Z[U],       V |-> U^2,       W |-> U^3
```

是同构。在 Roy 的 torus chart 上再局部化 `VW`；此时商为
`Z[U,U^-1]`，下述整数多项式恒等式在局部化前已经成立。对真实的一轴
`Ga x Gm^2` Roy 导子

```text
delta=partial_U+V partial_V+W partial_W                         (1.1)
```

本审计构造了长度三的 ambient conormal mapping cone

```text
C3=S -> C2=S^4 -> C1=S^6 -> S.                                (1.2)
```

它同时保存两个生成元的 returned columns、原 Koszul syzygy、其 Roy
提升及二阶 syzygy coherence。精确检查器证明 `d1 d2=0`、`d2 d3=0`，
并在两个 toy 相邻 multiplier windows 的共同 bulk 中逐层字面消去
`18` 个 `C1` 列、`12` 个 `C2` 列和 `3` 个 `C3` 列。评价也与同一复形兼容。

这关闭了“多生成元 + 一个真实 syzygy + 非切向 Roy 导子”的有限一阶原型，
不关闭任意素理想、任意自由分辨率、高阶 jet、实际 production windows、
returned-column 高度、Smith/Gram 同对象或 Gate G。

## 2. 非切向缺陷没有被隐藏

直接计算得

```text
delta(f)=V-2U,
delta(g)=W-V-UV.                                                (2.1)
```

在 `S/I=Z[U]` 中，二者分别为

```text
U^2-2U,       -U^2,                                            (2.2)
```

均非零。因此这里没有把 `I` 偷换成 differential ideal。对全局 multiplier
`h=U^m`，定义

```text
r_i=delta(h f_i),
s_i=delta(h) f_i,
c_i=h delta(f_i),
r_i=s_i+c_i,             (f_1,f_2)=(f,g).                      (2.3)
```

`c_f,c_g` 是两个显式 returned conormal columns。它们在商中通常非零。

## 3. syzygy-coherent mapping cone

按以下顺序固定 `C1` 的基：

```text
(r_f,r_g,-s_f,-s_g,-c_f,-c_g).                                (3.1)
```

`C2` 的四列为

```text
p_f=(1,0,1,0,1,0)^T,
p_g=(0,1,0,1,0,1)^T,
q_R=(g,-f,0,0,g,-f)^T,
q_S=(0,0,g,-f,0,0)^T.                                         (3.2)
```

前两列是两个 Leibniz cone cells。`q_S` 是静态 Koszul syzygy；`q_R`
把 shifted syzygy 与 returned columns 放在同一 ambient 复形中。确切地，

```text
g r_f-f r_g-g c_f+f c_g=0,
-g s_f+f s_g=0.                                                (3.3)
```

这两条等式都在 `S` 中成立，而不是仅在 `S/I` 中成立。

四个二阶 cells 仍有一个必须保留的 coherence relation：

```text
g p_f-f p_g-q_R-q_S=0.                                        (3.4)
```

故取

```text
d3=(g,-f,-1,-1)^T.                                             (3.5)
```

式 (2.3)、(3.3)、(3.4) 分别给出 `d1 d2=0` 与 `d2 d3=0`。这说明逐生成元
堆叠 principal cones 不足：若没有 `q_R,q_S,d3`，原关系分辨率的 syzygy
不会被链级保留。

从 Koszul 连接看，若 `d_K` 是 `(f,g)` 的 Koszul 微分，令

```text
C_1=(delta f,delta g),
C_2=(delta g,-delta f)^T.                                     (3.6)
```

则

```text
d_K C_2+C_1 d_K=0.                                             (3.7)
```

式 (3.2)--(3.5) 正是这个反交换恒等式的 based Leibniz totalization；
`C_1,C_2` 都没有在商中被置零。

## 4. toy 相邻窗口的字面消去

取

```text
B_L={m:0<=m<=3},       B_R={m:1<=m<=4}.                        (4.1)
```

共同标签是 `m=1,2,3`。所有列由全局标签 `(degree,role,m)` 生成，因此两侧
共同部分不是抽象同构，而是同一个 based polynomial complex。检查器将 `d1`
的每个多项式列展开到同一整数单项式基中，并验证左右列加相反号后逐项为零；
同时验证 `d2,d3` 的全部 incidence columns 逐项相同。

精确计数为

```text
degree 1: 3*6=18 columns,
degree 2: 3*4=12 columns,
degree 3: 3*1= 3 columns.                                     (4.2)
```

这比主关系原型多验证了一层：不仅 returned relation columns 消去，生成元间
syzygy 的 lift 和 syzygy coherence 也随共同 bulk 一起消去。

## 5. 评价兼容

在通用关系点（torus chart 中取 `z!=0`）

```text
(U,V,W)=(z,z^2,z^3)                                            (5.1)
```

上，`s_f,s_g` 为零，而

```text
ev(r_i)=ev(c_i).                                               (5.2)
```

returned conormal vector 与 returned syzygy face 在 `S/I` 中均非零；它们
之所以不破坏链恒等式，是因为 (3.3)--(3.7) 在商前已经成立，而不是因为评价
把缺陷抹掉。此兼容只证明图交换，不证明这些非零评价具有 Roy 所需的小值。

## 6. 对 Gate G 的精确推进

本原型把 `SL-3c` 的已验证范围从“一个 principal relation”推进到：

```text
two-generator regular prime;
one nontrivial Koszul syzygy;
one genuine non-tangent Roy axis;
first Leibniz jet;
toy multiplier-adjacent common bulk;
chain degrees 1,2,3.
```

仍开放的最小推广不是再证明一次 `r=s+c`，而是：

1. 对任意有限自由分辨率构造全部 connection-defect matrices `C_j`，并证明
   每层 `d C+C d=0` 及其高阶 Hasse/Leibniz coherence；
2. 将这些 cells 放入真实 multiplier/jet/mode-colour forward-closed windows；
3. 对 returned columns 证明次临界整系数高度和 Roy 全盒小值；
4. 将该复形与同一原格的四面、Smith、评价及 T2 metric 总化。

因此 Gate G 仍是 `partial`，Gate I 与 Schanuel 仍未关闭。

## 7. 可迁移的方法论

多生成元非切向商的正确链级模板是：

```text
static resolution d
  -> compute the commutator/connection defect C=[delta,d]
  -> retain C on every resolution degree
  -> totalize d and C before quotient/evaluation
  -> add one higher coherence cell for every syzygy relation
  -> cancel adjacent bulk only by global based labels.
```

仅检查每个生成元的 Leibniz 恒等式会遗漏 syzygy coherence；仅检查 `H_0`
会把非切向缺陷删掉；仅在商后验证等式则无法区分真正的链同伦和被关系理想
强制为零的伪兼容。这三条构成可复用的失败证书。

## 8. 精确检查器

运行：

```text
python computations/t4_multigenerator_conormal_syzygy.py
```

输出明确记录 `actual_production_windows_verified=False`、
`higher_jets_verified=False`、`arbitrary_prime_claimed=False` 和
`gate_g_closed=False`。
