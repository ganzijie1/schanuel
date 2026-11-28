# OpenAI 张量渐近谱欧式几何对 Schanuel 工具链的审计

日期：2026-11-25

## 0. 结论

审计对象是 OpenAI 2026-11-24 版《Euclidean geometry in the
asymptotic spectrum of tensors》。论文的主对象是**有限站点上的张量半环谱点**：
谱点对直和可加、对张量积可乘、对局部线性限制单调。论文证明可把张量指标放入
实 Hilbert 空间，使二元共享标签的价格等于欧式距离，有限多点共享标签的价格
等于其凸包的归一化平均宽度。

对当前 Schanuel 路线的严格结论如下。

1. **没有可直接闭合当前瓶颈的新定理。** 论文没有 polynomial right inverse、
   Krylov/Popov 最小基、Smith 指数、整数高度、Pluecker 行列式商或指定坐标的
   稳定帧下界。文中的 Hilbert 空间是“指标的放置空间”，不是
   `H_(L,K)(U)x=e_(J,d)` 的系数 Hilbert 空间。
2. **有一个值得保留但尚需新桥梁的范式。** 把对象组织成带预序的半环，构造
   对直和/张量积兼容的价格，再用张量幂把固定复制数和有限选择开销摊薄。
   这与当前“分母与输出常数同时缩放，项目比值不付分母”的思想相容，但论文
   的严格谱比较是非有效的，不能给出随 `A,B,K,L` 增长的系数界。
3. **平均宽度不能替代稳定右逆。** 把分布选择子的列视为欧式空间中的站点后，
   最小 `l1` 右逆是对称列凸包在目标方向的 Minkowski 泛函；平均宽度只是平均
   支撑函数，不能控制一个指定方向的内半径。没有额外的小球/帧下界时，从
   mean width 到右逆范数的推理无效。
4. **最有价值的新试验方向不是照搬均宽公式，而是“指向帧半环 + Gram/Pluecker
   正和”。** 先检验指向帧的商范数能否满足足够强的乘法与直和律；同时用
   oversampling 后的 Gram 矩阵和 Cauchy--Binet 平方和保留相邻小行列式的整体
   抵消。它仍需独立证明多项式次数、算术高度和一份 Hasse--Smith 界。

因此，本论文应列为**方法论启发与形式化组件来源**，不应列为 Schanuel 工具链
已经成熟或稳定右逆已经解决的证据。

## 1. 官方来源与核验范围

只使用 OpenAI 官方 `openai/math` 仓库中的版本：

- [发布 README](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md)
- [官方论文 PDF](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)
- [论文 LaTeX 源目录](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build)
- [README 指向的 Lean 均宽定理](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean#L98-L104)
- [README 指向的矩阵乘法形式化范围](https://github.com/openai/math/blob/main/lean/docs/107.md)

本地核验的 PDF 为 86 页，SHA-256 为
`7800F8D812FEFB03A080BAF10662FA905CB932AAA3DA94C8897EB8477FC385E5`。
除全文文本抽取外，视觉检查了主定理、严格谱比较证明和均宽证明所在页面，公式、
定理编号与 LaTeX 源一致。

## 2. 论文实际证明了什么

### 2.1 谱点与价格

对固定站点集 `J`，论文考虑张量半环：

```text
X <= Y                 局部线性映射把 Y 限制到 X
F(X tensor Y)=F(X)F(Y)
F(X direct_sum Y)=F(X)+F(Y)
X <= Y  =>  F(X)<=F(Y).
```

对非零张量定义价格 `H(T)=log_2 F(T)`。乘法变为加法，限制只能降低价格。
二元共享比特给站点间伪度量。普通和不是半环直和，但论文得到有限选择界

```text
H(sum_i T_i)
 <= max_i H(T_i) + delta(S) log_2(number of terms).       (2.1)
```

这条式子说明有限分支只付对数开销；它并不构造各分支间的 Bezout 系数。

### 2.2 三个核心结果

论文主定理 1.1 断言，对任意域 `k` 和实 Hilbert 空间 `K`，存在兼容价格系统，
使：

```text
binary wire(u,v)                 cost = ||u-v||,
shared q-label on finite S       cost = W(conv S) log_2 q,
H(T;tx)                          = t H(T;x).
```

这里 `W` 是归一化平均宽度，线段的平均宽度等于线段长度；平面三角形的值为周长
的一半。定理 1.2 是每个域上存在任意有限维谱平面。定理 5.3 说明，一旦谱价格在
欧式平面上满足兼容性，共享标签价格被几何强制为平均宽度。

与当前问题最接近的三个中间机制是：

- **严格谱比较（Lemma 2.2）**：若所有谱点都有 `F(X)<F(Y)`，则存在固定整数
  `K>=1`，使所有 `m>=1` 都有 `K Y^m >= X^m`。
- **精确扩张（Theorem 3.1）**：可在两个站点之间插入新站点，同时保留旧张量的
  全部谱值，并指定两段距离之和。
- **共同凸性（Proposition 3.3）**：多个指标沿同步测地线移动时，张量价格共同
  凸；随后得到 CAT(0) 扩张与欧式平面刚性。

严格谱比较的证明经过群完备化、对所有非零张量局部化、凸锥分离、紧致性和清除
分母。它只证明 `K` 存在，没有 `K` 的可计算表达，更没有输入格式、秩、系数高度
意义下的统一上界。

### 2.3 均宽证明的输入

均宽定律不是“任意有限向量族都有稳定逆”的结论。它使用的输入是：

1. 对有限接收者集合的单调性；
2. 相交集合上的次模性；
3. 指标位置的共同凸性；
4. 两点价格恰为距离；
5. 三点价格不超过半周长；
6. 平移不变、正齐次和 Minkowski 加法结构。

这些输入确定的是**共享对角张量的标量价格**。它们没有涉及列矩阵的最小奇异值、
指定目标方向、整数格内容或多项式矩阵的模像。

## 3. Lean 形式化的准确边界

官方 README 的措辞是：在一个凸欧式 chart 上，假设对角价格共同凸，形式化证明
共享比特价格等于归一化平均宽度；另有 catalog 描述矩阵乘法应用范围。核查代码
与这一措辞一致。

`SpectralFlatLaw.lean` 中的主结论
`flatDiagonalLaw_chart` 和 `flatDiagonalLaw_isometry` 明确接受：

```text
hjoint : P.JointlyConvexDiagonal hX
he     : chart/isometry preserves distances.
```

然后调用已形式化的单调性、相交次模性、两点公式、三角形半周长界和抽象
`flatDiagonalLaw`，推出 `P.diagonal (S.image e)=meanWidth S hS`。所以该文件形式化
的是**条件式的欧式 chart 对角定律**，不是当前多项式右逆问题，也不能从文件名
推断已形式化 Schanuel 所需的高度理论。

相关仓库确实还有严格比较、共同凸性、CAT(0) 扩张和谱平面的较大 Lean 模块。
但 README 链接的 `docs/107.md` 所声明的应用范围是精确方阵/矩形矩阵乘法指数；
它没有声明 Smith/Popov/Pluecker 高度或超越数论结论。审计中没有发现 `sorry`
出现在上述均宽主文件及其直接检查的核心依赖里，但这只说明这些抽象定理通过了
Lean 检查，不扩大其假设或适用对象。

## 4. 与当前分布选择子的对象级比较

当前目标是对

```text
H_(L,K)(U)=[A_U^m J^k v],
J=S+N,
A_U=2^S exp(U N),
```

构造指定坐标 `(J,d)` 的多项式右逆

```text
H_(L,K)(U) x(U)=e_(J,d),                              (4.1)
```

并同时控制：

```text
deg_U x,
log ||x|| (archimedean projective ratio),
primitive finite content / adjacent Smith index.
```

两套理论的对象不相同：

| 张量欧式几何 | 当前 Schanuel 选择子 |
|---|---|
| 固定有限站点上的张量半环 | `Q[U]` 上的矩形多项式 Krylov 矩阵 |
| 实数值谱点 | 指定坐标的模像/右逆向量 |
| 张量直和与张量积 | 列 oversampling 与多项式系数提升 |
| 局部线性限制预序 | `H(U)x(U)=e` 的整除和模像条件 |
| 欧式放置距离 | 系数范数、Gram 矩阵与算术格 |
| 平均宽度的标量价格 | 一个目标方向的 quotient norm |
| 固定但非有效的复制数 `K` | 必须显式次临界的高度和 Smith 界 |

特别要避免符号误读：论文的 `H(T;x)` 是对数谱价格；当前的 `H_(L,K)(U)` 是
Krylov 矩阵，二者没有同一性。

## 5. 三类判定

### A. 现在可以直接使用的内容

这里“直接使用”仅指无需假装论文已证明右逆界的严格辅助原则。

1. **固定开销的张量幂摊薄原则。** 若已独立构造一族 `n` 次幂对象，且额外复制数
   或分支数的对数为 `o(n)`，则归一化对数价格中该开销消失。这可作为当前
   “清分母同时放大输出，项目比值不付共同分母”的一致性检查。它不能替代证明
   分母确实只以共同尺度出现。
2. **有限选择只应付 `log M`，而非逐项行列式乘积。** 式 (2.1) 支持当前拒绝
   “先取两个巨大最大子式再做 gcdex”的方向；若未来能把局部选择子真正放入
   一个满足普通和界的价格系统，`M` 个 chart 的选择开销应是对数级。论文不提供
   所缺的 chart 粘合映射。
3. **共同凸性必须在正确对象上先证明。** 论文的成功依赖价格对所有指标同步移动
   的共同凸性，而不是对每个坐标分别凸。对当前问题，这直接提示任何 Gram/框架
   方案都必须证明整体的矩阵凸性或算子凸性，不能把逐列估计相加后声称稳定。

这些是 proof-design 约束，不是关闭 (4.1) 的新引理。

### B. 只能类比，必须先造桥梁的内容

1. **严格谱比较 vs. 稳定右逆。** `F(X)<F(Y)` 对所有谱点推出幂上的稳定限制，
   形式上很像“所有局部障碍消失后存在统一右逆”。但论文的常数非有效，且没有
   把多项式模像的素理想/Smith 障碍刻画成全部谱点。因此目前只能类比。
2. **共享标签复制 vs. 分布 selector。** 论文用插值、退化与张量幂把标签复制到
   新站点，固定插值开销最终消失。当前要把单节点高阶 selector 分布到多个节点，
   但节点列不是共享对角标签，且必须保留 `U` 上的多项式恒等式和整数内容。
3. **平均宽度 vs. oversampled frame。** 平均宽度可描述列凸包的平均投影大小，
   oversampling 也会增大列凸包；然而右逆需要指定方向的覆盖半径。平均量到最坏
   方向需要额外 isotropy、small-ball 或受控 leverage 定理。
4. **CAT(0) 扩张 vs. Gram 正定锥。** 正定 Gram 矩阵也有自然非正曲率几何，
   `e^*G^{-1}e` 是目标 leverage。可以尝试用增添节点块导致 `G` 单调增加、逆矩阵
   算子凸等事实建立稳定性；这不是论文定理的实例，因为论文的点是站点位置，
   不是 Gram 矩阵。
5. **网络压缩/催化线 vs. 相邻 Pluecker chart。** 论文通过保留共享资源、最后摊销
   来避免逐门成本，方法上接近“相邻 chart 的耦合抵消先于高度估计”。但它没有
   determinant-line、Cauchy--Binet 或整数外幂估计。

### C. 对当前瓶颈无关或不能提供所需结论的内容

1. 任意有限维谱平面的存在本身不推出 `H_(L,K)(U)` 的 right primeness。
2. 三角形半周长、一般凸包均宽公式不推出最小奇异值或目标行的最小范数。
3. 矩阵乘法指数、sunflower、FFT 和电路下界应用不提供超越数论的有限处估计。
4. 论文中的 exterior algebra 用于移动指标和 crossing 恒等式，不是当前 Pluecker
   商的算术 determinant-line 控制。
5. 紧致性选择的常数 `K` 没有输入高度依赖，不能放入 Roy 指数预算。
6. 域扩张下谱点联合值不变不等于整数模型下 Smith 指数受控；前者允许渐近和
   非有效紧致性，后者要求逐素数的一份显式原始格界。

## 6. 为什么 mean width 不控制右逆：精确诊断

固定实参数 `U`，记矩阵列为 `h_i(U)`，定义对称列凸包

```text
C_U = absconv{h_i(U)}.
```

则目标 `e=e_(J,d)` 的最小 `l1` 右逆范数恰为

```text
kappa_U(e)
 = inf { ||x||_1 : H(U)x=e }
 = gauge_(C_U)(e).                                      (6.1)
```

其对偶形式是

```text
kappa_U(e)
 = sup { <y,e> : |<y,h_i(U)>|<=1 for every i }.          (6.2)
```

平均宽度 `W(C_U)` 只积分各方向的支撑函数。可以让一个高维对称凸体在绝大多数
方向很宽，但在指定方向 `e` 极薄；此时 `W(C_U)` 大，而 (6.1) 仍很大。故下列推理
是无效的：

```text
oversampling -> mean width grows -> selected right inverse is small.
```

要修复至少需要证明以下之一：

```text
C_U contains c times a controlled ellipsoid in the target direction;
the target leverage e^* (H H^*)^{-1} e is uniformly small;
a small-ball inequality holds for the structured Krylov columns;
the relevant target lies in a quantitatively thick exposed face.
```

论文没有提供这些桥梁。

## 7. 可检验的新路线

### 7.1 指向帧半环可行性测试

定义对象 `F=(V,(h_i),e)`，其中 `e` 是指定目标；把允许的列操作、目标保持线性映射
和节点块追加组织成预序。候选价格可从

```text
kappa_1(F)=inf{||x||_1: sum_i x_i h_i=e}
```

或其倒数/对数组合构造。第一步不是引用 Strassen，而是逐条验证：

```text
tensor product: kappa(F tensor G) ?= kappa(F) kappa(G),
direct sum:     candidate price 是否真正可加，
restriction:    是否单调，
normalization:  是否排除零目标和退化对象。
```

目前只显然有部分次乘性；直和通常给 `max`、`sum` 或混合律，而未必满足谱点所需
的精确加法。如果这里失败，就不能调用论文的严格谱比较。应先在小模型上找反例，
避免建立一个并不存在的谱半环。

### 7.2 Gram--Cauchy--Binet 的正和替代两子式 Bezout

对固定乘数次数 `q`，把多项式恒等式 (4.1) 提升为有限有理线性系统
`Phi_q x=e`. 最小 `l2` 解满足

```text
||x_min||_2^2=e^T (Phi_q Phi_q^T)^(-1)e.                (7.1)
```

增添节点块使 Gram 矩阵按 Loewner 序增加，因此 (7.1) 单调下降。这与现有 exact
oversampling 数据完全一致。再用

```text
||x||_1 <= sqrt(number of lifted columns) ||x||_2
```

只付对数级维数成本。Cauchy--Binet 把 `det(Phi Phi^T)` 写成所有最大子式平方和，
而目标 leverage 的分子是相邻余子式的平方和。这个表达保留了 chart 间的整体
抵消，避免选择两个子式后做高条件数 gcdex。

待证的关键不是均宽，而是结构化 Christoffel/leverage 界：

```text
log(e^T (Phi_q Phi_q^T)^(-1)e)
 <= O(K log K + A log(B+2) + B^2 log(B+2) + L^2).        (7.2)
```

随后仍须单独证明 primitive Hasse--Smith 界；实 Gram 正和不会控制有限素数。

### 7.3 张量幂摊销的合格使用条件

若尝试把 (7.1) 张量化，必须同时记录三种统一性：

1. 复制常数 `K(A,B,K,L)` 的对数必须在 Roy 预算内，而非只对固定格式存在；
2. 张量幂后的局部限制必须回到原来的多项式恒等式，而非仅逐点实数解；
3. 清分母后输出常数与系数必须共同缩放，剩余原始内容由一份 Smith 定理控制。

论文只自动处理“固定格式、`m -> infinity`”的第一类摊销，不提供参数增长的一致性。

## 8. 对当前路线的具体决策

1. 保留现有 `DISTRIBUTED-SELECTOR-KRYLOV-POPOV-REDUCTION` 为主线；OpenAI 论文
   不替换 Forney/shifted-Popov 的次数问题，也不替换 Hasse--Smith 的有限处问题。
2. 在 archimedean 分支增加一个独立的 **lifted Gram leverage** 目标，优先验证
   Cauchy--Binet 平方和是否给出比最小范数脚本更可证明的闭式或递推。
3. 只在“指向帧半环”的乘法、直和、单调三条公理通过后，才考虑移植严格谱比较；
   在此之前不得把 `Lemma 2.2` 称为稳定右逆定理。
4. 不把 mean width、CAT(0) 或谱平面存在计入 Schanuel readiness gate。它们最多
   提供凸几何语言和 proof-design 模板。
5. 继续把 archimedean 项与 finite-place 项分离：Gram/Popov 控制项目范数，
   primitive Hasse--Smith 控制一份有限内容。论文的非有效清分母不能合并这两项。

## 9. 最终评级

| 候选工具 | 评级 | 原因 |
|---|---|---|
| 严格谱比较 | 仅类比 | 非有效，且当前模像障碍尚未谱化 |
| 共同凸性/CAT(0) | 仅类比 | 放置价格与系数 Gram 几何不是同一对象 |
| 平均宽度定律 | 当前右逆问题无直接作用 | 平均支撑不控制指定方向内半径 |
| 标签复制与幂摊销 | 方法论可用 | 可指导项目归一化，但无参数一致高度 |
| 普通和的 `log M` 开销 | 方法论可用 | 支持避免逐 chart determinant 乘积 |
| Lean 均宽模块 | 可复用形式化组件 | 条件式凸 chart 定理，不是右逆/Smith 模块 |
| 矩阵乘法应用 | 无关 | 不产生超越数论高度或局部格界 |
| Gram--Pluecker 正和路线 | 值得新增试验 | 是本审计导出的桥梁目标，不是论文已证结果 |

总评：**论文提供新的组织范式，但没有提供可直接导出 Schanuel 或闭合分布选择子
稳定右逆的工具。最可信的增量是把 oversampling 的最小范数计算改写为 lifted
Gram leverage 与全体 Pluecker 平方和问题，再与独立 Hasse--Smith 界配对。**
