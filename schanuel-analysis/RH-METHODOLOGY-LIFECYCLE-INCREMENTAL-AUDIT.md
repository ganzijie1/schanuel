# RH/GRH 证明方法论生命周期增量审计

日期：2026-11-26

## 0. 审计边界与增量

本文不宣称 RH 或 GRH 已被证明，也不把 Lean 中存在一个声明、脚本返回 `PASS`、导出对象可被
kernel replay，或某个局部恒等式闭合，升级为端到端数学证明。

现有 `RH-METHODOLOGY-COMPLETION-CONTRACT.md` 已按十八个纵向包检查 `M7/DP/X4/AC/OQC/FE`，
`RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` 已按十个横向层检查八个方法论维度。本文只增加第三种
不可替代的视角：**一个证明对象从被设计到被最终消费，依次承担哪些职责；每次跨阶段搬运必须
保存什么不变量；失败后应回到哪一个责任层修复。** 因而这里既不是结论清单，也不重新计算完成率。

结构化账本见 `computations/rh_methodology_lifecycle_incremental_audit.json`；检查器
`computations/rh_methodology_lifecycle_incremental_audit.py` 只核对 schema、状态、文档覆盖和少量
Lean 源锚点存在性，不检查数学真伪。

## 1. 生命周期总图

```text
L01 对象/身份
  -> L02 量词/依赖
  -> L03 有限化/紧致化
  -> L04 局部求解/异常分型
  -> L05 局部到整体装配
  -> L06 正规化/饱和/度量运输
  -> L07 常数/误差/一次收费
  -> L08 证书接口/真实消费
  -> L09 source--compiled--axiom--semantic--kernel 分层验证
  -> L11 活跃顶层消费

任一阶段失败 -> L10 失败证书 -> 回到拥有该不变量的最早阶段
```

这不是源码的时间顺序。实际证明会多次循环，例如局部分型暴露新异常后必须返回 L01 扩充对象，
度量比较发现重复收费后必须返回 L02/L07 重写依赖和所有者。它是责任顺序：后阶段不能补造前阶段
从未提供的不变量。

| id | 承重职责 | 必须保存的不变量 | 当前状态 | 精确未闭合点 |
|---|---|---|---|---|
| L01_OBJECT | 对象设计与身份 | supplier/consumer 使用同一正规化对象、域、角色、格、行列式线和度量 | partial | 尚无覆盖全部角色表示的全语料 object-key graph |
| L02_QUANTIFIER | 量词与依赖设计 | 常数不得依赖之后选择的 row/cover/family member | partial | 分支量词前缀尚未合并成顶层 dependency DAG |
| L03_FINITE | 有限化与紧致性 | 每个有限替身有返回原问题的 soundness map，并核算 tail/endpoint | partial | exact finite identity、窗口截断、finite-family max、tower termination 尚无统一账本 |
| L04_LOCAL | 局部求解与异常分型 | 局部类型穷尽；异常 mode、重数和正规化各有类型 | partial | published local input 未逐字段绑定活动全局 consumer |
| L05_GLOBAL | 局部到整体 | 局部项进入共同全局对象，交换图/下降/积公式见证显式 | open | end-to-end 的 LG 对象图仍不存在；这是首个系统性阻塞 |
| L06_NORMALIZE | 正规化、饱和与度量运输 | adapter 必须是 equality/isometry 或唯一收费的不等式 | open | II1/II2/II4/III2 尚无共同格、共同 determinant line、共同 metric 桥 |
| L07_BUDGET | 常数、误差与一次收费 | 每项损失有唯一 owner；定量 consumer 只接显式 rate | open | 尚无全局 provider-typed budget DAG 与活动 terminal estimate |
| L08_CERTIFICATE | 证书接口与消费 | normalized type、实质 supplier、活动 consumer 三角一致 | partial | 全承重声明尚无完整 S3 级 interface census |
| L09_VERIFY | 形式化与计算验证 | source、compiled、axiom、semantic、artifact、kernel 互不替代 | partial | 缺 theorem-specific compiled edges、全语料语义账本和本机完整复现 |
| L10_FAILURE | 失败证书与修复回流 | no-go 有范围、复现见证、owner、blocked consumer，不能把抽样缺失写成全称不存在 | partial | 分支失败尚未统一成可路由 failure DAG |
| L11_CONSUME | 活跃顶层消费 | 每条边都是 term-level 使用，不是 import、同名或公式相似 | open | 深层 row/VWin supplier 尚未拼成 same-object/same-quantifier/once-paid 活动图 |

这里没有任何阶段标成 `closed_local`。原因不是局部成果不存在，而是表中单位是“覆盖整个活动证明的
生命周期职责”，不是单个引理。局部闭合仍应保留在原十八包和八维矩阵中。

## 2. 对象设计：把数学角色变成可运输对象

Lean 源码显示对象设计不是装饰性封装：`VWinAt` 把角色 `ψ`、统一常数 `Ct`、小参数、页函数、
窗口素数、尺度区间和 `VAt` 结论放进同一个量词化接口；`CountShape` 把 host、素数、系数域、次数、
角色和局部 case predicate 绑定为统一计数模板；`GD` 则把奇素数、奇偶性、虚二次域、判别式互素性、
角色条件和 Galois kernel 条件显式打包。

从这些实例可提炼出对象设计范式：

1. **角色对象而非裸数值。** 供应者输出的不只是一个界，还应携带 family member、local type、base
   field、normalization 和下游所需证明字段。
2. **身份优先于同构型。** 相同 rank、Smith 数据、维数或公式不能代替同一格、同一商和同一度量。
3. **异常数据内生化。** ramified、colour、obstruction、bad rank、cover/component 不应留在证明正文
   的隐含分支中，而应进入类型或证书。
4. **对象键贯穿生命周期。** 每次 adapter 必须说明保持了哪个 key，或支付了什么运输损失。

未闭合处不是“还缺一个统一命名”，而是没有一个机器可读的 object-key graph 能证明 I1--I4、
II1--II4、III1--III3、trace、geometry 和 determinant 分支最终都指向同一个活动 `VWin` 数据。

## 3. 证明分层与有限化

### 3.1 四种不能混同的有限化

现有证明至少使用四种机制：

| 机制 | 代表锚点 | 它解决什么 | 必须另证什么 |
|---|---|---|---|
| 精确有限恒等式 | `Deduction.ch_balance` | 用有限角色正交和局部分型消去大块贡献 | endpoint、factor-two、异常 orbit 的精确系数 |
| 稀疏窗口/截断 | `Deduction.zeroFree_of_rpow_window` | 把全域增长需求降为任意起点后的好窗口 | 尾项、窗口存在、参数量词和返回 `ZeroFree` 的链 |
| 有限尺度选择 | `UpperTheory.Top.exists_pageN` | 为每个尺度选择相邻二进制页 | 选择函数进入后续 `VWinAt` 时的统一性 |
| 有限族共同阈值/终止塔 | II3、III2 方法论账本 | 把逐对象 eventual 变成一次选择的共同阈值，或以严格下降终止 | family 有限性、阈值依赖、tower progress 和累计费用 |

“有限”本身不产生结论。每个机制都必须同时携带 construction、soundness/return map、loss owner、
endpoint convention 和 active consumer。当前材料分别解释了这些机制，但还没有统一的
finite-surrogate record，因此 L03 只能是 `partial`。

### 3.2 分层原则

证明的可复用分层不是“分析/代数/几何”三张目录，而是：

```text
规格层：Prop/structure 写出输入、输出、量词
构造层：产生窗口、局部模型、复形、格、行列式线或谱对象
消去层：orthogonality / mapping cone / involution / determinant telescope
定量层：阈值、tail、height、rank、metric defect、covolume
消费层：把证书投影到活动 VWin/EveryCharacter 路线
验证层：分别核对语义、编译依赖、公理和 kernel 工件
```

这解释了为何一个 kernel-valid 顶层项不能反向替代各层的语义与同对象审计。

## 4. 局部到整体机制图谱

不同分支使用的“整体化”并非同一黑箱：

| 机制族 | 局部数据 | 拼接器 | 守恒量/交换见证 | 主要风险 |
|---|---|---|---|---|
| Fourier/角色正交 | Frobenius、inertia、colour mode | 有限群正交与 partner involution | 群基数、fibre multiplicity、factor owner | 把数值相同的 factor two 混为同一来源 |
| 上同调 | local condition、Selmer、obstruction | mapping cone、PT、Euler characteristic | 同一复形、shift/sign、exactness | 只做维数账本而没有 actual thickening |
| Galois/自守下降 | local component、WD/rec parameter | base change、induction、descent | character/local-component compatibility | 同名 row 或 adapter 冒充深层 supplier |
| 迹公式/积公式 | finite/archimedean local terms | relative trace、product-one normalization | measure、place multiplicity、共同 family | 定性 existence 冒充 quantitative rate |
| 格/行列式塔 | local index、Gram、divisor、cover | saturation、determinant cocycle、slope/covolume | common lattice/line/metric、telescoping | 对同一损失跨层重复收费 |

因此 L05_GLOBAL 的退出证书不能是一条泛化的“local-to-global theorem”。它必须是一张活动组合图，
逐边写明所用拼接器和该拼接器特有的不变量。现有 gap matrix 已把端到端 `LG` 标成 open；本审计
进一步定位：L05 是生命周期中第一个系统性阻塞，L06/L07 的 metric 和 budget 问题在它之后继续阻塞。

## 5. 常数、误差与一次收费

可复用的新范式是 **owner-typed budget**，而不是“把所有误差都放大到一个常数”。它要求：

- 先在 L02 写量词和允许依赖，再选择常数；
- 先正规化再求和，禁止先聚合后补 place/degree/factor-two；
- cancellation-first：先消掉共同 cochain、共同 determinant increment 或 partner bulk，再界剩余 defect；
- qualitative/quantitative 分型：没有 rate、threshold 和 dependence 的输入不能进入最终指数；
- once-paid：rank、divisor、metric defect、height、ramification、tower energy 各有唯一 owner；
- terminal estimate 必须作用在 L01/L06 的同一个实际对象上。

`zeroFree_of_rpow_window` 展示了清晰的量词化窗口接口；`slope_bounds` 的证明体展示了另一种重要
组织方式：先由 `untwisted_choice` 合并选择并运输局部数据，再调用 `divisor_bounds_chain_weak`，最后用
dual-lattice measure 和 log-covolume identity 消费。它是值得迁移的方法形态，但不能单凭该定理名
推断 II1/II2/II4/III2 的全塔同对象桥已经闭合。

当前精确缺口是：分支预算账本很多，尚无一个最终 DAG 同时证明 unique owner、共同阈值、符号方向、
telescoping 和 active terminal consumer。因此 L07 保持 `open`。

## 6. 证书接口与自动化工具

### 6.1 证书三角

每个承重声明必须形成：

```text
advertised role
      |
normalized Lean type <-- substantive supplier closure
      |
active projections/consumers
```

`CountV : Prop` 只是规格接口；必须追到为它提供证明的深层 supplier 和真正消费它的 family route。
`everyCharacter_of_row` 则给出一个清楚的活动消费样本：同一个 row `h` 同时进入 literature record 和
`vwin_of_row h`，再产生 `EveryCharacter`。这条局部 term-level 边真实存在，但它并不自动证明 row 的
所有深层字段、语义和预算已经完成 reconciliation。

证书审计必须排除五种假闭合：import 可达、同名声明、薄 adapter、`True`/未投影字段、活动路线上的
退化模型。只有 normalized type、supplier、consumer 三边一致，才给予对应强度的信用。

### 6.2 自动化工具的职责边界

现有工具可归为：

1. declaration/import 索引和低内存定点扫描；
2. compiled constant slice、axiom/export ledger、hash 和 replay；
3. hypothesis-use、object-key、quantifier-prefix、rank-charge、factor-owner linter；
4. Smith、Gram、exterior power、有限矩阵和精确有理数计算；
5. cross-document status consistency 和失败证书回归检查。

这些工具分别能证明“文本/结构/有限计算/工件的某种事实”，不能共同自动升级为数学真理。本次检查器
尤其只做 `structure+source-anchor-presence`；它明确输出 `mathematical_completion=false`。

## 7. 失败模式与失败回流

失败证书也是方法论成果，但必须可路由：

| 失败模式 | 最早责任层 | 允许的结论 | 禁止的过度结论 |
|---|---|---|---|
| object drift / same-rank shortcut | L01/L06 | 当前 adapter 未证明同一对象 | 两个对象绝不可能建立桥 |
| quantifier reversal / hidden dependence | L02 | 当前 uniform theorem 不成立或未证明 | 每个点态版本都无用 |
| endpoint/tail/compactness leak | L03 | finite surrogate 缺 return-map 费用 | 原始无限命题为假 |
| local case missing | L04 | 分型不穷尽 | 全局机制无效 |
| compatibility/descent missing | L05 | 局部证书不能装配 | 局部定理本身错误 |
| non-isometric metric transport | L06 | 当前 Gram/quotient 比较无效 | 所有加权实现都不可能 |
| duplicate charge / missing rate | L07 | 当前指数预算不闭合 | 定性供应者为假 |
| dead field / thin adapter | L08 | 该接口不能提供所宣传内容 | 顶层结论必假 |
| build/OOM/artifact mismatch | L09 | 工件复现未闭合 | 数学证明失败 |
| inactive import/name-only edge | L11 | 该边不在活动 proof term | 同名定理不存在 |

当前缺少的不是更多失败例子，而是统一 failure DAG：每个 no-go 应带 reproducible witness、scope、owner、
blocked consumer 和 repair contract，并能回流到最早负责阶段。

## 8. Lean 源锚点核对

本审计只用少量锚点验证生命周期不是纯文档抽象：

- `CharacterBoxes/MainConclusion.lean`：`everyCharacter_of_row -> everyCharacter -> riemannHypothesis` 的
  最终消费形态；
- `CharacterBoxes/ExistsPageN.lean`：`VWinAt` 的外层量词与 `exists_pageN` 的有限尺度选择；
- `HeightAndVanishing/Counts.lean`：`GD`、`CountShape`、`CountV` 的对象/规格设计；
- `LandauTheorems/ZeroFreeOfRpowWindow.lean`：稀疏窗口到 zero-free 的适配；
- `LandauTheorems/ChBalance.lean`：局部类型、正交性与精确有限平衡；
- `BaseLevelBoundsWithCovolumeHolds.lean`：局部选择、divisor chain、dual lattice 和 covolume 的消费形态；
- `Main.lean`：发布导出的顶层声明存在。

锚点存在只支持“这些方法形态确实出现在源码中”，不支持全部传递依赖、语义忠实性或端到端完成。

## 9. 精确剩余队列

按依赖顺序，当前不能跳过的最小系统性队列是：

1. **L05_GLOBAL**：建立覆盖活动分支的共同对象/兼容图；否则局部成果无法无损组合。
2. **L06_NORMALIZE**：给 II1/II2/II4/III2 同一饱和格、based determinant line 和 metric/isometry。
3. **L07_BUDGET**：把所有 owner 合成一次收费 DAG，并取得实际 terminal estimate。
4. **L08/L09**：完成承重接口三角、theorem-specific compiled/axiom slice 与语义账本。
5. **L11_CONSUME**：将以上证书连接到真实 `VWin -> EveryCharacter -> export` proof-term 路线。
6. **L10_FAILURE**：把未闭合边做成能指回 1--5 的失败 DAG，防止同一错误以新名字重现。

因此本次增量审计的结论不是“方法论已整理完成”，而是把原有十八包和八维矩阵之间缺少的组合逻辑
显式化：方法必须作为带身份、量词、返回图、正规化、费用所有者和活动消费者的生命周期证书存在。
当前统计为 `7 partial / 4 open / 0 closed_local`；首个系统性阻塞是 L05，终端阻塞是 L11。
