# RH II4 relative trace/frame 与 III2 geometry/covolume tower：方法论第二遍

日期：2026-11-26

## 0. 审计目标与证据纪律

本次不再复述“II4 得到 near-orthogonality”“III2 得到 covolume bound”两个终点，而是追踪：

1. 每个定量字段由哪一种 provider 产生；
2. 哪些恒等式先消去正规化成本，哪些估计后来才消耗误差预算；
3. rank、place、row、cover 和 tower-length 在哪里已经计费；
4. 常数与阈值在 active family 量词中的真实位置；
5. 单 cover/单 row 的同对象正规化如何尝试升级为全塔 determinant-line 摊销；
6. 哪些机制已闭合、可迁移、RH 专用或仍缺证据。

必须先澄清一个结构事实：**II4 与 III2 不是一条“II4 输出直接作为 III2 输入”的源码调用链。** 它们是在更高层 top-chain 中并行提供不同性质的包：II4 提供 trace/HS frame 与相对迹定量接口，III2 提供几何比例、斜率/余体积和 cover descent 接口。两者只能在最终总账中通过显式对象桥、量词桥和唯一收费证书合并；不能因为都出现 `frame`、`energy`、`rank` 或 `covolume` 就共享预算。

证据状态采用两条正交轴：

```text
purpose  = QUAL-FINITE | QUANT-RATE
evidence = INTERFACE | TRANSFORMER | CORE-THEOREM | INSTANTIATED | COMPILED
```

`QUAL-FINITE` 只负责积分、换序、重排等合法性，可以逐对象有限；`QUANT-RATE` 真正进入 family/tower 指数，必须审计常数、阈值、参数依赖和收费次数。`CORE-THEOREM` 不能因公式看似 uniform 就自动升级为 `INSTANTIATED`；反过来，active binding 未闭合也不能抹掉已经 source-exact 的数学核心。

---

## 1. 两条并行方法链的总图

### 1.1 II4：relative trace/frame 链

```text
different-word geometry
  -> identity/Kpp exact zero                         [ZERO]
kernel expansion + one summable orbital majorant
  -> absolute convergence + HS identity             [SUM, QUAL-FINITE]
point count + b^-6 scale
  -> off-diagonal LinkS field                        [QUANT-RATE]

equal-word row main identity
  + PSD Gram/pair machinery
  + non-generic defect
  -> diagonal LinkS field                            [PSD, QUANT-RATE]

adm7/count
  -> total-mass LinkS field                          [NUMERIC]
standing scale hypotheses
  -> duS*Gam^2/Dstar normalization field             [EXACT-PROD]

large-gap Bessel + row recursion
  -> loop row estimate                               [THRESHOLD, QUANT-RATE]

finite-place self-dual measures + local densities
  -> Siegel--Weil Euler product                      [EXACT-PROD]

real-object finite energy
  -> placewise HS diagonalization
  -> energy_prod = Kpl^f
  -> kpl_pow = root-discriminant exponent
  -> Theorem-B restriction estimate                  [EXACT-PROD + NUMERIC]

all fields synchronized under one family threshold
  -> LinkS / FrameF / higher top-chain consumer.
```

### 1.2 III2：geometry/covolume tower 链

```text
toroidal/log-KS compactification
  + proportionality
  + top-Chern/reference-volume equality
  -> one component degree scale                      [GEOMETRIC EXACTNESS]

cover degree + nef lower/upper share
  + twisted-bundle degree
  + short integral sections
  + component height
  + arithmetic Hilbert--Samuel
  -> finite-component mean-height lower bound        [GEOMETRIC RATE]

terminal row: LowDefectCondition
interior row:
  deep cover + strict progress + ring comparison
  + jointly injective descent maps
  + cover-rank growth + minimal generator + flatness
  -> LowAt for every row                              [ROW/COVER RATE]

Gram + recursion + truncation + bad set
  + lambda + size + core + low bound
  -> lcv/D <= mainT + (C1+C2+1)*unitE
  -> CovolumeBoundOfX                                [POINTWISE/FAMILY RATE]

selected linked bundle + RecTied
  -> L3 / top-chain covolume consumer                [TOWER SEMANTICS OPEN]
```

### 1.3 共同方法论，但不是共同 provider

两条链共享三种抽象纪律：

- 先建立精确恒等或 exact zero，再估计剩余项；
- 把 rank/place/row/cover 费用绑定到唯一 provider 和唯一 charge site；
- 常数与阈值必须在消费者所需的外层量词之前选择。

它们不共享具体预算：II4 的 HS energy、`duS/Dstar`、`Kpl^f` 和 trace frame，不是 III2 的 descent-map squared norm、bad-rank share、Petersson lattice 或 cover determinant line。任何合并都需要新的 same-object/isometry 证书。

## 2. II4 第一阶段：`LinkS_at` 是四字段同步契约

`LinkS_at` 不是“一个误差界”，而是四个同时成立的不同义务：

```text
scale       : C0^-1 <= duS(u)*Gam^2/Dstar <= C0
offDiagonal : hsSq(u,u') <= (1+eta0)*duS(u)duS(u')/Dstar
diagonal    : hsDiagFull(u) <= e0*duS(u)
totalMass   : Dall <= (1+eta1)*Dstar
```

`LinkS` 再要求 `eta0`、`eta1` 和 `sqrt(e0)` 同时小于 `exp(-x^(eps/8))`。同步发生在阈值和 record 装配层，不意味着四字段来自一个标量 majorant：

- scale 来自 standing normalization；
- off-diagonal 来自 `Conclusion1` 中的 different-word 几何与 kernel/HS 路线；
- diagonal 经 `diag_unproj` 使用 equal-word main term 和 PSD pair machinery；
- total mass 单独来自 `adm7`/count provider。

`linkS_concl` 只把不同供应者的字段一次装入 record。它不能被解释为“同一 majorant 投影出三种误差”，更不能据此宣称三个预算只付一次。

**方法论沉淀。** 接口同步与 provider 同一性必须分开。一个 record 可以是同步门，却不是共享预算的证据；共享预算需要 provider 实例、索引集和收费对象都相同。

## 3. II4 第二阶段：off-diagonal 的 exact-zero + one-majorant 结构

### 3.1 先把几何项严格消成零

不同 word 情形先由 `KppOffC` 处理 identity/`Kpp` 几何项。路线不是“把所有项都估成很小”，而是：

```text
orbit relevance split
  -> non-relevant terms vanish by LemmaVC
  -> relevant different-word term lies in zero geometric component
  -> covariance + Schur orthogonality
  -> exact zero.
```

严格为零不消耗指数预算。若把这一层降格成小误差，会同时浪费误差指数并掩盖表示论输入的真实作用。

### 3.2 再对剩余解析核使用一个可和主控量

`KExpansionC` 通过 slab covering、double-coset regrouping、stabilizer fundamental domains 和 measurable Poincare series 得到 kernel expansion。`OOLintSumC` 则由：

```text
columnwise pointwise majorant, exact constant c=1
  + finite Levi representative count CountC
  + slab cover/invariance
  -> OOLintSum < top.
```

`ooIntAllC_holds_of` 与 `absConvC_holds_of` 是对同一个 substantive premise 的两个投影：这里才是真正的“一量多用”。但该量属于 `QUAL-FINITE`，只证明积分和换序合法；`CountC` 的固定对象常数 `M` 不进入 family 指数。

### 3.3 从合法展开到定量 overlap

绝对收敛之后，`normSq_K0_eq_hilbertSchmidt` 将 analytic kernel remainder 精确识别为 Hilbert--Schmidt norm。`packageTie` 再加入 point-count 和 `b^-6` 缩放，才得到 off-diagonal 的 `QUANT-RATE` 字段。

**证伪边界。** 不能从 `OOLintSumC` 的逐对象有限性要求 family-uniform `M`，那会制造虚假缺口；也不能把 `OOLintSumC` 当作最终 overlap rate，那会漏掉真正的 point-count、scale 和 family binding。

## 4. II4 第三阶段：equal-word 主项与 PSD diagonal

different-word 的 Schur 消失在 equal-word 处不成立。equal-word 必须重新建立：

```text
pinned Theorem-B + generic/non-generic row data
  -> stepAnalyticCGP_of_steps
  -> stepAnalyticGP_of
  -> genCutP_of_steps
  -> rowMainEqP_of_cut
  -> exact main-term identity.

pair-degree counting
  + PSD Gram sums
  + pair splitting/subfamilies
  + corank positivity
  + TermsGGBound
  -> kernel_diagonal_positive
  -> diagonal_positive_final
  -> diagonal defect field.
```

这里的 `PSD` provider 与 off-diagonal 的 `ZERO/SUM` provider 不同。若试图把 equal-word 当作 off-diagonal 的连续极限，会丢掉 identity/main term，并很可能把 diagonal rank 收两次。

## 5. II4 第四阶段：loop、finite Euler 与 real energy 必须分账

### 5.1 Loop provider

`loop_rows_closed_gap` 的输入包括 gap、`BesselOfW`、large-gap Bessel/Whittaker 数据、`WuDecayOfGap`、row finite-dimensionality、local `J`、normalized unipotent covolume、stabilizer-covolume 和 family row bounds。`loopRows_of_rowsFinDim` 才把它接到 active family。

它不由 `OOLintSumC` 或 `linkS_concl` 提供。阈值通过 `max/sC'/sCl` 合并，阈值数量不能再乘成 row/rank 费用；`RowsND/RowsDeg/RowsOne` 已是 recursion 输出，也不能再按 row dimension 粗乘。

### 5.2 Finite-place Euler provider

Siegel--Weil 路线依次构造有限 covolume、标准局部 Haar、自对偶 adelic/Hermitian measure、Gram-fibre density、rank recursion、pure-tensor Euler product 和 mean integrability。`unit_product_closure_properties` 与 `rescale_tprod` 用 product-one 精确消去局部缩放。

该 Euler product 服务 equal-word main term。它不是 orbital kernel summability，也不是 infinite-place energy product。局部 density 公式即使 source-exact，仍需证明 active consumer 使用完全相同的 rank、bad-place set、form 和 measure normalization。

### 5.3 Rank-one Bessel 与 real-object energy provider

Theorem-B 的 restriction input由另一条链产生：

```text
realObj_inInfinityX_jsz
  -> EnergyFin
  -> energy_prod
  -> norm_eq
  -> uniform_restriction_of_energy
  -> uniform_restriction_bound
  -> rowDataUnifN_of_6.
```

`energy_prod` 在每个无限位选择 measurable diagonal section，把积分改写为 local mass，并取有限乘积得到 `Kpl^f`；`kpl_pow` 已将地方数 `f` 精确吸收到 root-discriminant 指数。`norm_eq` 再把 amplitude product 与 `intCe` 化为两个 normalized unipotent covolume 和 real mass，随后才用 positivity、`eN_le` 与 root-discriminant bound 做估计。

rank-one Bessel torus 另由 `one_bessel_torus_bound -> rankOne_core` 提供，依赖低 `K`-type、smooth matrix-coefficient decay、large/small cell factorization 和 diagonal covariance。它也不能与 global energy product 合并为一个黑箱。

**核心范式。** local analytic energy 与 global arithmetic exact product 是两级账本：第一层证明积分/HS 对角化，第二层证明 `Kpl^f`、root discriminant 和 normalized covolume 的精确关系。只有第二层完成后，后续不得再乘无限地方数。

## 6. II4 的 provider-typed budget 与 rank-charge lint

### 6.1 Provider 类型

建议对每个定量字段同时记录：

```text
ZERO       strict geometric/representation-theoretic vanishing
SUM        one summable nonnegative majorant
PSD        positive-semidefinite Gram/pair energy
EXACT-PROD exact product formula or normalization identity
THRESHOLD  eventual bound joined by maximum
NUMERIC    final explicit absorption
```

只有 provider 类型、实例和索引集相同，才能宣称一份预算复用。相同 record、相同 theorem 文件或相同数值指数均不够。

### 6.2 唯一收费点

| 费用 | 已经在哪里计费 | 后续禁止项 |
|---|---|---|
| wordwise HS | off-diagonal 的 `duS(u)duS(u')/Dstar`；diagonal 的 `e0*duS(u)` | 汇总时再乘 frame cardinality 或 ambient rank |
| pair degree | `kppDiag_of_pairs` 的 `duC`/Gram pair machinery | 外层再按 pair 数或 representation dimension 乘一次 |
| place energy | `energy_prod -> Kpl^f -> kpl_pow` | 再乘 infinite-place count |
| Euler scaling | `rescale_tprod` 的 product-one cancellation | 每个 local scalar 的绝对值重新累加 |
| loop threshold | `max/sC'/sCl` | 把阈值个数解释成 rank/row multiplier |

这是静态 `rank-charge lint`：它不证明数学 provider，却能阻止 source-exact 局部定理在装配时被重复收费。

## 7. II4 的 active-family 量词绑定

II4 的真正退出条件不是再证明一遍局部公式，而是给每条 `QUANT-RATE` 边建立机器可读 ledger：

```text
declaration and proof supplier;
all quantified family/tower parameters;
exact constant/exponent used downstream;
threshold dependence;
unique charge site;
active consumer occurrence;
compiled dependency closure.
```

当前状态应细分，而非笼统称“证明了/未证明”：

| Provider | 当前证据 | 未闭合部分 |
|---|---|---|
| kernel summability | direct source chain closed for one majorant/many projections | finite-index deeper/compiled reconciliation；用途仅 QUAL-FINITE |
| LinkS provider graph | direct provider graph已重构 | 每个 QUANT-RATE 常数的 active-family 声明级绑定与 compiled closure |
| loop | assembly/body 可见 | large-gap amplitude、endpoint expansion、stabilizer/local-J 常数及 family 量词 |
| Bessel shell | 2,776 行 transformer body 实质存在 | `JMeas`、`ExFam`、最低 K-type、两条 one-step estimate 等 open inputs |
| real energy | exact product 与 restriction implication 可见 | convergence/harmonic descendants及 family uniformity |
| local density/Euler | rank recursion、density、Euler law、rank-one normalization 等 core source-exact | active-consumer parameter binding、外围 imports、compiled closure |
| real covolume core | source-exact | adelic consumer integration 和剩余分类/运输 descendants |

因此 `II4_PROVIDER_GRAPH=PROVED` 与 `II4_ACTIVE_FAMILY_BINDING=OPEN` 可以同时为真；`CORE-THEOREM` 与 `INSTANTIATED` 不应混淆。

## 8. III2 第一阶段：quantifier-first 几何供应者

III2 的量词骨架强于“固定 row 后存在常数”：

```text
outer family datum
  -> exists C and one eventual threshold x0
  -> forall sufficiently large x and family point p
  -> forall row i
  -> forall good cover Y
  -> forall relevant component/weight Z,u1
  -> geometric predicate.
```

`LiftsCondition` 与 `CoversCondition` 将 `C,x0` 放在 row、cover、component 之前。于是 CoverDegree、Share、Height、Hilbert--Samuel 等主接口已证明**单 family 内 row/cover/component 统一性**；常数可依赖 outer family datum，但不依赖 `x,p,i,Y,u1,Z`。

这仍不等于全塔无损组合。`forall i : Fin m` 只说明每一行都满足统一不等式，不说明把 `m` 行相加、相乘或跨 determinant line 运输时不产生 `m` 倍损失。

## 9. III2 第二阶段：从 compactification 到 component mean height

### 9.1 同一 cover 内的正规化链

```text
ToroidalForFanKS
  -> one Y.U compactification/model
Proport(Y.U)
  -> growthOn = topDeg and positive vZero
EqVolume(Y.U)
  -> vZero equal across components of this Y.U
CoverDegree
  -> DegAt(delta,dg,rhoB)
ShareCondition
  -> ShareAt(binT*dg,rkC,zed)
HeightCondition
  -> component average with lenT and unitE
HilbertSamuel
  -> HSAt(binT*dg,lenT*ht,degC,unitE)
UniformLowerBoundOfSums
  -> finite-component mean-height lower bound.
```

主接口中的量词和显式常数已相当具体：

- twisted-bundle degree 使用固定 `C=120`；
- short-generator norm 使用 `C=2000+Cb+C2`，wrapper 再产生 `C*693`；
- height row 使用 `C4+C6+C7+C0*C7`；
- Hilbert--Samuel row 使用 `10000+2*Cp`；
- component mean-height error 为 `CU=2*(3*C1+C2+4)`。

这些显式常数不是自动 closure。还必须确认 `Cb,C2,Cp` 的外层依赖、Petersson/flat/degree convention，以及深层 Tamagawa、short-span、nef、Hodge、arithmetic HS 供应者。

### 9.2 已闭合的单 cover 一致性与未闭合的 cross-cover 一致性

在同一个 `Y.U` 中，`Proport -> EqVolume -> DegAt -> ShareAt -> HeightAt -> HSAt` 的命名接口保持 component object 一致，mean-height consumer 也在一个 cover 内调和 unweighted component average 与 `binT*dg`。

仍缺三项跨层正规化：

1. 一个定理同时记录 `vZero/topDeg/growthOn`、`dg`、flat degree、`degC`、Petersson norm、Haar covolume 和最终 lattice covolume 使用同一 convention；
2. 证明 component average 与 degree/share normalization 在 cover 改变后仍兼容；
3. 将一个 cover 内的 `EqVolume` 升级为相邻 cover/row 的同一 based determinant-line 运输。

因此“每层公式精确”不推出“跨层正规化相同”。

## 10. III2 第三阶段：row/cover 进度与一次能量预算

### 10.1 well-founded row chain

每个 row 要么 terminal，要么进入 deep cover：

- terminal 使用明确的 `LowDefectCondition`；
- interior 由 `DeepExistence` 选 cover；
- consecutive weight gaps、strict antitonicity 与 minimal-level generator 防止停滞；
- `CoverRank` 在 `zed <= min(1/2,b/(PP*kap))` 下提供 rank growth；
- `DeepGoodness` 保持 regularity、正 negative-weight rank、有限 components 和非空 good component。

这是一条有终止度量的状态机，而非重复同一个 operator norm inequality。

### 10.2 jointly injective descent 取代逐层昂贵逆算子

`MapsCondition` 选择短 integral cusp vector，构造 character-projected multiplication maps，利用 level determinant 证明共同核为零，并控制平方范数总和。关键预算是：

```text
|G|^3 * exp(C*z^9)^2 <= exp(2*b),  using z^12 <= b.
```

因此成本按整族 maps 的 summed squared norm 一次进入 ambient budget，而非每层乘一个 inverse norm。joint injectivity 只排除 common kernel；若 determinant line 或 metric 漂移，它不能修复正规化失配。

### 10.3 truncation、flatness 与 bad-rank dilution

- truncation 是 orthogonal group-algebra idempotent；一个 group-cardinality multiple 保持整数格，log cost 只付一次；
- flatness correction 为固定 `11*CA+83`；
- interior row error 为 `2*(CF+CU)+9`，最终 lower constant 为 `max CD (2*(CF+CU)+9)`；
- bad lattice rank share 至多 `3*exp(-x^(ez/7))`，并以

```text
12*exp(-x^(ez/7))*(x^A+x^B+C1+C2+1) <= 1
```

在一个共同阈值后吸收 polynomial Gram/height loss。

这说明不需要全空间 operator norm 都很小；只需困难方向占指数小的 rank share，且其单方向损失至多统一多项式。

## 11. III2 第四阶段：`CovolumeBoundOfX` 的一次装配

`CovolumeBoundOfX` 由八个 eventual 条件装配：

```text
Gram, recursion, truncation, bad set,
lambda, size, core, low bound.
```

最终 `lcv_le` 先做 good/bad lattice slope comparison，再用 bad-rank absorption 得到：

```text
lcv/D <= mainT + (C1+C2+1)*unitE.
```

`CovolXOfSteps.covolX_of_lift_bounds_and_coreLe` 只返回一个外层常数 `C0=C1+C2+1`，然后对 row `i` 点态调用 `lcv_le`。`EventualL3OfCovolume` 也只取共同最大阈值；这两个 assembler **没有**对 row 数求和或相乘。

这个事实排除了把 `sqrt(X)` 人工乘在最终 wrapper 上，但尚未证明整个塔无损。真正剩余问题被定位到：

```text
(p.S false).L3 (p.N C CH) 的语义；
selected point/row chain 的构造；
相邻选择是否保持同一 based determinant line；
下游是否又对 pointwise row predicate 求和。
```

若 `L3` 已联合编码整条链，则 pointwise assembler 是所需 one-budget interface；若 `L3` 只是之后被累计的单行谓词，损失会在下游出现。现有文档尚未闭合这个消费者级区别。

## 12. 全塔 determinant-line 摊销：已知充分条件与当前缺口

### 12.1 可接受的 loss-free 机制

全塔一次收费需要同时满足：

```text
one rational subspace / quotient;
one saturated integral lattice at every transition;
one compatible Gram/Petersson metric;
one based determinant line transported through the chain;
finite relative index and archimedean Gram use the same basis change;
product formula cancels that common scale;
descent maps pay one summed-energy budget;
bad directions pay only their exponentially small rank share;
terminal row has an independent estimate;
all eventual thresholds join by max after uniform finiteness is proved.
```

在这些条件下，有限处 Smith/index 与无限处 Gram 不是每层两个独立损失，而是同一 determinant ratio 的两种实现；joint energy 也不是每层 inverse norm 的乘积。

### 12.2 当前仍缺的 `ChainCompositionCertificate`

需要一个显式链证书至少记录：

```text
outer family data;
admissible chain and m(X) bound;
object key and based determinant line at every node;
transition isometry/index/product-formula identity;
per-transition vs once-paid charge ownership;
joint descent-energy inequality;
terminal estimate;
final error after substituting m(X).
```

现有 III2 已给出 one-family/one-threshold 的 row/cover/component uniformity，也证明最终 assembler 自身没有 row multiplier；但还没有一个 theorem-level ledger 同时给出 chain-indexed determinant identity、`m(X)` 代入和 `L3` 消费语义。这正是 full-tower rate 不能标 closed 的原因。

## 13. II4 与 III2 的共同正规化装配原则

### 13.1 能共享的是纪律，不是未经证明的对象

两包都遵循“先 exact identity，再 numeric estimate”：

- II4：exact zero、HS identity、Euler product-one、`energy_prod/kpl_pow`；
- III2：common determinant ratio、cover degree/share identity、component mean-height、good/bad rank split。

两包都采用“一次收费”：

- II4：word rank、pair degree、place count、Euler scaling、loop thresholds；
- III2：truncation denominator、descent-map energy、flatness、bad-rank share、maximum threshold。

但要在 global top-chain 中合并，仍需明确：

1. II4 frame metric 与 III2 Petersson/quotient metric 是否同一对象或有精确 isometry；
2. `Dstar/Dall/duS` 与 III2 rank/degree normalization 是否存在合法换算，而非数值相似；
3. normalized unipotent covolume、Haar/Petersson covolume 和 arithmetic `lcv` 的 measure conventions；
4. 两边的 family thresholds 是否在同一个 outer datum 后、同一 host/row 前选择；
5. 同一 rank/place/cover cost 是否已在一边支付。

没有这些桥，两个正确局部结论只能并列进入总账，不能相互抵销。

### 13.2 不应合并的相邻路线

- `FrameNumberBoundFamily` 走 finite-place slope/fullness/rank-weighted average，不是 II4 trace/HS frame；
- `Compl3` 走显式高度项消去，也不是 `LinkS_at` provider；
- III2 descent-map energy 不是 II4 real-object `energy_prod`；
- finite-place Siegel density product 不是 infinite-place energy product；
- theta `EndA/EndB` 的 contraction/uniqueness engine 不是 covolume slope amortization engine。

这些路线可在更高层共同被消费，但不能提前共享 provider 或预算。

## 14. 可迁移的新范式与工具

### 14.1 Provider-typed budget graph

每条边不仅记录 theorem 名，还记录 `purpose`、provider type、索引集、输出常数、阈值依赖、charge owner 和 active consumer。它能同时防止“逐对象有限性被误报为 family rate”和“source-exact core 因 consumer binding 开放而被整体说成未证明”。

### 14.2 Exact-cancellation certificate

适用于 Euler、energy、determinant/height product：

```text
local factors are nonzero;
global quantity equals local product exactly;
normalization scalars satisfy product-one;
closed exponent already includes place/rank multiplicity.
```

证书成立后，只允许估计化简后的全局量，禁止重新累加局部绝对值。

### 14.3 Rank-charge lint

静态检查每个 `rank/place/word/pair/row/cover` 因子第一次出现的位置和下游 reuse site。它不替代证明，但能阻止最常见的维数重复乘法。

### 14.4 Quantifier-first proportionality ledger

几何估计进入 slope 前必须记录：常数和阈值之前有哪些参数；正规化量是什么；uniform-in-objects 还是 compositional-in-chain；费用按 transition 支付还是按 determinant line 一次支付。

### 14.5 Joint-energy 替代逐层逆界

一族低复杂度 maps 若共同核为零，并有 summed squared norm bound，就可能用一份 ambient energy 替代每层 inverse norm。该机制可迁移，但前提是所有 maps 作用于兼容的 saturated quotient 和 metric。

### 14.6 Bad-rank dilution

困难方向无需逐个有小 norm；只要其 rank share 指数小、单方向损失统一多项式，就可在共同阈值后吸收。这比全空间最坏 operator norm 更适合高秩/多窗口问题。

### 14.7 Filtered progress + terminal estimate

III2 的 row/cover chain 提供可迁移状态机：每个非终端 grade 严格推进，终端有独立估计。失败只表示 common kernel、停滞或未付 metric cost；只有再加 equivariance 与 classification/irreducibility，才能升级为 symmetry。

## 15. RH 专用输入

以下不是可直接迁移的通用工具：

- II4 的 unitary word dimensions、`Dstar/Dall`、Theorem-S row data、`Kpp` orbit geometry、large-gap discrete series、Bessel torus、Hermitian Siegel density、`Kpl` 和 root-discriminant 指数；
- III2 的 theta/period lattices、toroidal/Siegel compactification、log-KS、top-Chern/invariant volume、nef Hodge bundles、twisted bundle、arithmetic Hilbert--Samuel、Petersson metric、specific cover degree/share 和 Green cuspidality；
- top-chain 中 `RecTied`、`L3`、linked bundle 和 EveryCharacter 的具体消费者语义。

迁移时只能复用接口形状和证伪规则，不能把这些 RH provider 改名后当作新领域的供应者。

## 16. 闭合状态总表

| 方法链部分 | 已闭合到何种程度 | 仍缺证据 |
|---|---|---|
| II4 `LinkS_at` 四字段与 direct provider graph | source/direct assembly 已重构 | 每条 QUANT-RATE 的 active-family 量词、常数、compiled edge |
| II4 off-diagonal ZERO + SUM | exact-zero、kernel expansion、one-majorant 多投影在直接层闭合 | 深层 finite-index/library 与 compiled reconciliation |
| II4 equal-word/PSD diagonal | main assembly 与 PSD 结构已定位 | 更低 Theorem-B/orbit/generic-height descendants 的完整闭包 |
| II4 loop | row recursion 与 assembly 明确 | large-gap/local-J/stabilizer 常数及 family rate |
| II4 local density/Euler | core source-exact | active consumer 参数/测度绑定、外围 imports、compiled closure |
| II4 Bessel shell | substantive transformer body 已证明 | open hypothesis fields 的供应与编译闭包 |
| II4 real energy | `EnergyFin -> energy_prod -> norm_eq -> restriction` 主链明确 | 最低 decay/convergence descendants 与 family uniformity |
| III2 one-family quantifier order | 一个常数/阈值先于 row/cover/component，主接口已审计 | outer dependencies 的全表与 compiled closure |
| III2 same-cover geometry normalization | `Proport -> EqVolume -> Deg/Share/Height/HS -> LowAt` 主接口闭合 | deepest compactification/nef/Hodge/HS/Tamagawa leaves |
| III2 row/cover progression | terminal/interior 完备分支、strict progress、joint maps、bad-rank absorption 已审计 | shared foundation 与深层 supplier provenance |
| III2 `CovolumeBoundOfX` assembler | 显式常数、最大阈值、无 row-count multiplier | `L3` 下游消费与 chain semantics |
| III2 full tower determinant amortization | sufficient contract 已提炼 | chain-indexed determinant identity、`m(X)` 代入、cross-cover metric/normalization |
| II4/III2 global combination | 并行 top-chain 角色已区分 | exact same-object/isometry、measure/rank translation、global unique-charge ledger |

## 17. 退出 partial 的联合验收证书

### 17.1 II4

需要机器可读的 `QUANT-RATE` graph，逐边给出 supplier、所有 family/tower 参数、消费常数、阈值依赖、唯一收费点、active occurrence 和 compiled closure。

### 17.2 III2

需要一个 theorem-level `ChainCompositionCertificate`：

```text
outer family parameters
  -> one C and x0 independent of row/cover/component
  -> one normalized determinant object at every level
  -> admissible m(X) and strict progress
  -> joint-energy/once-paid transition identity
  -> terminal estimate
  -> final rate after substituting m(X).
```

### 17.3 联合 top-chain

需要一张全局对象与收费表，证明 II4 trace frame、III2 covolume lattice 及相邻 II2/II3 对象在实际消费者处究竟是同一对象、精确等距运输，还是仅并列输入。只有前两种情况才允许跨包抵销；第三种情况必须各自收费。

## 18. 对后续超越数论工具链的实际含义

可迁移的不是“相对迹 + 几何余体积会自动证明 Schanuel”，而是一套更严格的候选验收标准。候选超越数论框架只有同时给出下列对象，才算真正吸收了 II4/III2 方法：

1. provider-typed 的局部/全局预算图，而非同名 lemma 清单；
2. 一个跨窗口/层级不漂移的饱和 quotient、Gram metric 和 based determinant line；
3. exact-zero 或 exact-product 先行，随后才做 numerical absorption；
4. 一族联合注入 maps 的 summed-energy 证书；
5. 指数小 exceptional-rank share 对统一多项式损失的吸收；
6. 常数和阈值先于全部窗口、颜色、chart、component 和 host 的量词证明；
7. 显式 filtration length 代入后的最终误差，而不是逐层 uniform 的口头推断；
8. source、instantiated family theorem、compiled closure 三层证据分离。

目前 RH 材料已把这些接口、反例类型和若干核心供应链提炼得很清楚，但还没有提供 Schanuel 专用的同对象实例，也没有替代指数代数独立性所需的核心 defect source。工具链已适合严格筛选和证伪候选方案，尚不足以据此宣称可直接导出 Schanuel 证明。
